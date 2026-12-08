"""Materialize review targets; never overwrite CVAT exports or independent snapshots."""
from pathlib import Path
import json,hashlib,copy
from xml.etree import ElementTree as ET
from defusedxml.ElementTree import parse

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'handoff/GroupReview/review_targets'

def main():
    spec=json.loads((ROOT/'handoff/GroupReview/review_decisions.json').read_text(encoding='utf-8'))
    trees={}
    for owner,modalities in spec['sources'].items():
        trees[owner]={}
        for kind,source in modalities.items():
            path=ROOT/source['path']
            raw = path.read_bytes()
            expected = source.get('sha256_git_lf')
            actual = hashlib.sha256(raw.replace(b'\r\n', b'\n') if expected else raw).hexdigest()
            if actual != (expected or source['sha256']):
                raise ValueError(f'Snapshot changed: {path}; re-review before applying.')
            trees[owner][kind]=parse(path)
    def image(owner,kind,name):
        hits=[n for n in trees[owner][kind].getroot().findall('image') if n.get('name')==name]
        if len(hits)!=1:raise ValueError((owner,kind,name))
        return hits[0]
    def shape(owner,name,change):
        im=image(owner,'oms',name)
        hits=[n for n in im.findall('box') if n.get('label')==change['label'] and n.findtext("attribute[@name='seat']")==change['seat']]
        if len(hits)!=1:raise ValueError((owner,name,change))
        node=hits[0]
        if 'bbox' in change:
            for k,v in zip(('xtl','ytl','xbr','ybr'),change['bbox']):node.set(k,f'{v:.2f}')
        if 'occluded' in change:node.set('occluded',str(int(change['occluded'])))
        for k,v in change.get('attributes',{}).items():
            attr=node.find(f"attribute[@name='{k}']")
            if attr is None:attr=ET.SubElement(node,'attribute',{'name':k})
            attr.text=str(v)
    for decision in spec['decisions']:
        owner,kind,name=decision['primary_owner'],decision['kind'],decision['image']
        for change in decision['changes']:
            if kind=='oms':shape(owner,name,change);continue
            im=image(owner,kind,name)
            hit=[n for n in im.findall('skeleton') if n.findtext("attribute[@name='seat']")==change['seat']]
            if len(hit)!=1:raise ValueError((owner,name,change['seat']))
            skel=hit[0]
            for node in list(skel):
                if node.tag=='points':skel.remove(node)
            for p in change['points']:
                ET.SubElement(skel,'points',{'label':str(p['id']),'source':'file','outside':str(int(p['state']=='outside')),
                    'occluded':str(int(p['state']=='occluded')),'points':f"{p['x']:.2f},{p['y']:.2f}",'z_order':'0'})
    for change in spec['additional_shape_actions']:
        shape(change['owner'],change['image'],change)
    for decision in spec['scope_decisions']:
        im=image(decision['owner'],'pose',decision['image'])
        for n in list(im.findall('skeleton')):
            if n.findtext("attribute[@name='seat']")==decision['seat']:im.remove(n)
    output=[]
    for owner,modalities in trees.items():
        for kind,tree in modalities.items():
            root=tree.getroot()
            if root.find('meta') is not None:raise ValueError('Unexpected metadata')
            ET.indent(root)
            dest=OUT/owner/f'{kind}.xml'
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(ET.tostring(root,encoding='utf-8',xml_declaration=True))
            output.append({'path':dest.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(dest.read_bytes()).hexdigest()})
    for kind in ('oms','pose'):
        root=ET.Element('annotations');ET.SubElement(root,'version').text='1.1'
        images=[copy.deepcopy(im) for owner in trees for im in trees[owner][kind].getroot().findall('image')]
        for i,im in enumerate(sorted(images,key=lambda x:x.get('name'))):im.set('id',str(i));root.append(im)
        ET.indent(root)
        dest=ROOT/f'handoff/GroupReview/reviewed_candidate/{kind}.xml'
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(ET.tostring(root,encoding='utf-8',xml_declaration=True))
    (OUT/'manifest.json').write_text(json.dumps({'status':'Review targets, NOT actual CVAT exports after owner edits','outputs':output},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Wrote 6 owner review targets + 2 reviewed candidate XMLs; all input exports unchanged.')

if __name__=='__main__':main()

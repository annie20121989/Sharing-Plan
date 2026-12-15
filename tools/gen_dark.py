"""產生分帳小幫手的深色模式 CSS：每條規則後面插一條 :where(html.dark) 版本。
用法：python3 tools/gen_dark.py index.html  → 先清掉舊的深色規則再重新產生（可重跑）。
改了淺色 CSS 之後重新跑一次即可。需要 pip install tinycss2。"""
import re,sys,colorsys,tinycss2
HEX=re.compile(r'#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b')
RGBA=re.compile(r'rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(?:,\s*([\d.]+)\s*)?\)')
def parse_hex(h):
    h=h.lstrip('#')
    if len(h) in (3,4): h=''.join(c*2 for c in h)
    r,g,b=(int(h[i:i+2],16)/255 for i in (0,2,4)); a=int(h[6:8],16)/255 if len(h)==8 else None
    return r,g,b,a
def fmt(r,g,b,a):
    if a is None or a>=0.999: return '#%02X%02X%02X'%tuple(round(max(0,min(1,x))*255) for x in (r,g,b))
    return 'rgba(%d,%d,%d,%s)'%(round(r*255),round(g*255),round(b*255),('%.2f'%a).rstrip('0').rstrip('.'))
def hls_map(r,g,b,mode):
    h,l,s=colorsys.rgb_to_hls(r,g,b)
    if mode=='bg':
        if l>=0.72:
            if s<0.06: h,s=330/360,0.08
            l=0.135+(1-l)*0.55; s=min(s,0.5)*0.45
        elif l<0.3: l=max(l*0.75,0.08)
        else: l=l*0.85
    elif mode=='fg':
        if l<0.6:
            if s>0.22: l=min(0.8,0.5+l*0.55)
            else: l=0.92-l*0.45
    elif mode=='line':
        if l>=0.7:
            if s<0.06: h,s=330/360,0.06
            l=0.22+(1-l)*0.45; s=min(s,0.4)*0.5
    elif mode=='accent':
        if l<0.6: l=min(0.66,l+0.18)
    return colorsys.hls_to_rgb(h,l,s)
def map_color(tok,mode):
    m=HEX.fullmatch(tok)
    if m: r,g,b,a=parse_hex(tok)
    else:
        m=RGBA.fullmatch(tok)
        if not m: return tok
        r,g,b=(float(m.group(i))/255 for i in (1,2,3)); a=float(m.group(4)) if m.group(4) else None
        if a is not None and a<0.5 and mode in ('bg','line'):
            # 半透明白色疊在深色上維持；半透明淺色底 → 換深色
            if min(r,g,b)>0.9 and max(r,g,b)-min(r,g,b)<0.02: return tok
    r,g,b=hls_map(r,g,b,mode)
    return fmt(r,g,b,a)
def map_value(v,mode):
    v=re.sub(r'\bwhite\b','#FFFFFF',v)
    out=RGBA.sub(lambda m:map_color(m.group(0),mode),v)
    out=HEX.sub(lambda m:map_color(m.group(0),mode),out)
    return out
def prop_mode(name):
    n=name.lower()
    if n.startswith('--'):
        if any(k in n for k in ('ink','mute','txt','fg')): return 'fg'
        if any(k in n for k in ('border','line','input')): return 'line'
        if any(k in n for k in ('bg','card','soft','tint','paper')): return 'bg'
        if n.endswith('-dark') or n in ('--pay','--get','--ochre-ink','--danger'): return 'accent'
        return None
    if n in ('color','-webkit-text-fill-color','caret-color','text-decoration-color','fill','stroke'): return 'fg'
    if n.startswith('background'): return 'bg'
    if n.startswith('border') or n.startswith('outline') or n=='box-shadow' or n=='column-rule-color': return 'line'
    return None
W=':where(html.dark)'
def dark_sel(sel):
    # :where() 不加權重，深色規則緊跟在原本規則後面 → 原本的權重和先後順序都不變
    out=[]
    for s in sel.split(','):
        s=s.strip()
        if not s: continue
        if s.startswith(':root'): out.append(':root:where(.dark)'+s[5:]); continue
        if re.match(r'html\b',s): out.append('html:where(.dark)'+s[4:]); continue
        out.append(W+' '+s)
    return ','.join(out)
def dark_rule(n):
    sel=tinycss2.serialize(n.prelude).strip()
    decls=tinycss2.parse_declaration_list(n.content,skip_whitespace=True,skip_comments=True)
    ds=[]
    for d in decls:
        if d.type!='declaration': continue
        mode=prop_mode(d.name)
        if not mode: continue
        v=tinycss2.serialize(d.value).strip()
        if not (HEX.search(v) or RGBA.search(v) or re.search(r'\bwhite\b',v)): continue
        nv=map_value(v,mode)
        if nv!=v: ds.append('%s:%s%s'%(d.name,nv,' !important' if d.important else ''))
    return (dark_sel(sel)+'{'+';'.join(ds)+'}') if ds else ''
def is_dark(n): return n.type=='qualified-rule' and ':where(html.dark)' in tinycss2.serialize(n.prelude) or (n.type=='qualified-rule' and ':where(.dark)' in tinycss2.serialize(n.prelude))
def build(nodes,count,inprint=False):
    out=[]
    for n in nodes:
        if is_dark(n): continue
        if n.type=='qualified-rule':
            out.append(tinycss2.serialize([n]))
            if not inprint:
                d=dark_rule(n)
                if d: out.append(d); count[0]+=1
        elif n.type=='at-rule' and n.lower_at_keyword in ('media','supports') and n.content is not None:
            pre=tinycss2.serialize(n.prelude)
            pr=inprint or (n.lower_at_keyword=='media' and re.search(r'\bprint\b',pre) is not None and not re.search(r'screen',pre))
            inner=build(tinycss2.parse_rule_list(n.content,skip_whitespace=False,skip_comments=False),count,pr)
            out.append('@'+n.at_keyword+pre+'{'+''.join(inner)+'}')
        else:
            out.append(tinycss2.serialize([n]))
    return out
EXTRA='/*DARK-EXTRA*/html.dark{--bg:#161214;--ink:#E8E1E4;--mute:#A3989C;color-scheme:dark}html.dark body{background:var(--bg)}html.dark input::placeholder,html.dark textarea::placeholder{color:#857A7E}/*DARK-EXTRA-END*/'
def main(path):
    s=open(path,encoding='utf-8').read()
    m=re.search(r'<style>(.*?)</style>',s,re.S); css=m.group(1)
    css=re.sub(r'/\*DARK-EXTRA\*/.*?/\*DARK-EXTRA-END\*/','',css,flags=re.S)
    css=re.sub(r'/\*DARK-START\*/.*?/\*DARK-END\*/','',css,flags=re.S)
    count=[0]
    new=''.join(build(tinycss2.parse_stylesheet(css,skip_whitespace=False,skip_comments=False),count))
    new=new.rstrip()+'\n'+EXTRA+'\n'
    s=s[:m.start(1)]+new+s[m.end(1):]
    open(path,'w',encoding='utf-8').write(s); print('dark rules',count[0])
if __name__=='__main__': main(sys.argv[1])

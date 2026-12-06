FN='DejaVu Sans'
HDR=lambda extra='': f'node [fontname="{FN}", fontsize=10]; edge [fontname="{FN}", fontsize=9, arrowsize=0.7, color="#333333"]; {extra}\n'
PUR='#611bb8'; LIL='#f3ecfb'; GRY='#e8eef5'
def cls(name, attrs=(), ops=(), stereo=None, abstract=False, fill=LIL, border=PUR):
    n=f'<I>{name}</I>' if abstract else name
    top=f'<TR><TD><FONT POINT-SIZE="8">«{stereo}»</FONT></TD></TR>' if stereo else ''
    a=''.join(f'<TR><TD ALIGN="LEFT" BORDER="0">{x}</TD></TR>' for x in attrs)
    o=''.join(f'<TR><TD ALIGN="LEFT" BORDER="0">{x}</TD></TR>' for x in ops)
    sec=''
    if attrs or ops:
        sec='<HR/>'+(a if attrs else '<TR><TD> </TD></TR>')
        if ops: sec+='<HR/>'+o
    return f'<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="2" BGCOLOR="{fill}" COLOR="{border}">{top}<TR><TD><B>{n}</B></TD></TR>{sec}</TABLE>>'

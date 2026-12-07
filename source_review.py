"""P075 static AST review only. The supplied source is NEVER compiled/executed."""
import ast,hashlib

def review(text):
    tree=ast.parse(text,mode='exec')
    lines=text.encode('utf-8').splitlines(keepends=True)
    findings=[]
    for n in ast.walk(tree):
        if not isinstance(n,ast.Call):continue
        rule=None
        if isinstance(n.func,ast.Name) and n.func.id=='eval':rule='dynamic-eval'
        if isinstance(n.func,ast.Attribute) and n.func.attr in {'run','call','Popen'} and isinstance(n.func.value,ast.Name) and n.func.value.id=='subprocess' and any(k.arg=='shell' and isinstance(k.value,ast.Constant) and k.value.value is True for k in n.keywords):rule='shell-true'
        if isinstance(n.func,ast.Attribute) and n.func.attr=='execute' and n.args and isinstance(n.args[0],ast.JoinedStr):rule='sql-interpolation'
        if rule:
            start=sum(map(len,lines[:n.lineno-1]))+n.col_offset
            end=sum(map(len,lines[:n.end_lineno-1]))+n.end_col_offset
            findings.append({'rule':rule,'line_start':n.lineno,'line_end':n.end_lineno,'byte_start':start,'byte_end':end,'span':text.encode()[start:end].decode(),'source_sha256':hashlib.sha256(text.encode()).hexdigest(),'scope':'seeded static pattern; contextual exploitability not certified'})
    return sorted(findings,key=lambda f:(f['line_start'],f['byte_start']))

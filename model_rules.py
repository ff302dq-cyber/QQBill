"""专属模型规则：后台的规则文本和对话框指令共用同一份数据。
一行一条：QQ号 范围 模型名。同一个人有多条符合时，排在上面的优先。"""

DEFAULT = "默认"  # 模型名写这个，表示这个范围不换模型
_SCOPE_ALIAS = {"all": "全部", "private": "私聊", "group": "群聊"}


def _parse(line):
    parts = line.strip().split(None, 2)
    if len(parts) < 3:
        return None
    return parts[0], _SCOPE_ALIAS.get(parts[1], parts[1]), parts[2].strip()


def _applies(scope, group_id):
    if scope == "全部":
        return True
    return scope in ("群聊", group_id) if group_id else scope == "私聊"


def _covers(outer, inner):
    """outer 范围是否把 inner 整个包在里面"""
    return (outer == inner or outer == "全部"
            or (outer == "群聊" and inner not in ("全部", "私聊")))


def find_model(rules, qq, group_id=""):
    """这个人在这里该用的模型，没有规则返回 None"""
    for line in str(rules or "").splitlines():
        r = _parse(line)
        if r and r[0] == str(qq) and _applies(r[1], str(group_id or "")):
            return None if r[2] == DEFAULT else r[2]
    return None


def set_model(rules, qq, scope, model=None):
    """改掉某人在某个范围的模型，返回新的规则文本。model 为空表示恢复默认。
    只动这个人在该范围内的规则，其他人的规则和写了一半的行原样保留。"""
    qq = str(qq)
    kept, first, wider = [], None, False
    for line in str(rules or "").splitlines():
        r = _parse(line)
        if r and r[0] == qq:
            if first is None:
                first = len(kept)
            if _covers(scope, r[1]):
                continue
            wider = wider or _covers(r[1], scope)
        kept.append(line)
    # 还有范围更大的规则压着时，恢复默认也要留一行，否则会落到那条规则上
    if model or wider:
        kept.insert(len(kept) if first is None else first, f"{qq} {scope} {model or DEFAULT}")
    return "\n".join(kept)

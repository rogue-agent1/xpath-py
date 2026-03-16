class Element:
    def __init__(s, tag, attrs=None, text=""):
        s.tag = tag; s.attrs = attrs or {}; s.text = text; s.children = []
    def add(s, child): s.children.append(child); return child
    def __repr__(s): return f"<{s.tag}>"
class XPath:
    @staticmethod
    def query(root, path):
        parts = [p for p in path.split("/") if p]
        return XPath._match(root, parts, 0)
    @staticmethod
    def _match(node, parts, idx):
        if idx >= len(parts): return [node]
        part = parts[idx]; results = []
        # Parse tag and optional predicate
        tag = part; pred = None
        if "[" in part:
            tag, pred_str = part.split("[", 1)
            pred = pred_str.rstrip("]")
        for child in node.children:
            if tag == "*" or child.tag == tag:
                if pred:
                    if pred.startswith("@"):
                        attr, _, val = pred[1:].partition("=")
                        val = val.strip("'\"")
                        if child.attrs.get(attr) != val: continue
                    elif pred.isdigit():
                        # positional (1-based)
                        pos = int(pred)
                        same = [c for c in node.children if c.tag == child.tag]
                        if same.index(child) != pos - 1: continue
                results.extend(XPath._match(child, parts, idx + 1))
        return results
def demo():
    root = Element("html")
    body = root.add(Element("body"))
    div1 = body.add(Element("div", {"class": "main"}))
    div1.add(Element("p", text="Hello"))
    div1.add(Element("p", text="World"))
    div2 = body.add(Element("div", {"class": "sidebar"}))
    div2.add(Element("p", text="Side"))
    print(f"//p: {XPath.query(root, 'body/div/p')}")
    print(f"div[@class=main]/p: {XPath.query(root, 'body/div[@class=main]/p')}")
    print(f"Count p: {len(XPath.query(root, 'body/div/p'))}")
if __name__ == "__main__": demo()\n

class HTMLNode:
    def __init__(self, tag: str | None = None, value: str | None = None, children: list["HTMLNode"] | None = None, props: dict[str,str] | None = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("to_html is not implemented")

    def props_to_html(self) -> str:
        if self.props is None:
            return ""
        stringbuilder = []
        for atr in self.props:
            stringbuilder.append(f" {atr}=\"{self.props[atr]}\"")
        return "".join(stringbuilder)

    def __repr__(self) -> str:
        if self.props is None:
            return f"HTMLNode({self.tag},{self.value},{self.children})"
        return f"HTMLNode({self.tag},{self.value},{self.children},{self.props})"

class ParentNode(HTMLNode):
    def __init__(self,tag : str,children : list["HTMLNode"],props : dict[str,str] | None = None):
        super().__init__(tag,None,children,props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("parent node doesn't have a tag")
        if self.children is None or len(self.children) == 0:
            raise ValueError("parent node doesn't have children")
        string_builder = []
        string_builder.append(f"<{self.tag}{self.props_to_html()}>")
        for child in self.children:
            string_builder.append(child.to_html())
        string_builder.append(f"</{self.tag}>")
        return "".join(string_builder)
    
    def __repr__(self) -> str:
        if self.props is None:
            return f"ParentNode({self.tag},{self.children})"
        return f"ParentNode({self.tag},{self.children},{self.props})"

class LeafNode(HTMLNode):
    def __init__(self,tag :str | None,value :str,props : str = None):
        super().__init__(tag,value,None,props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("value of leaf node is None")
        if self.tag is None:
            return self.value
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        if self.props is None:
            return f"LeafNode({self.tag},{self.value})"
        return f"LeafNode({self.tag},{self.value},{self.props})"
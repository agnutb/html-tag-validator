from stack import Stack

VOID_TAGS = {
    "br",
    "hr",
    "img",
    "meta",
    "link",
    "input",
}
def find_tag_end(content, start):
    quote = None
    for i in range(start + 1, len(content)):
        char = content[i]
        if quote:
            if char == quote:
                quote = None
        else:
            if char == '"' or char == "'":
                quote = char
            elif char == '>':
                return i
    return -1

def valid_tag_name(tag_name):
    if not tag_name or not tag_name[0].isalpha():
        return False

    return all(c.isalnum() or c in "-:" for c in tag_name)



def validate_html(file_name):
    try:
        file = open(file_name, 'r', encoding = 'utf-8')
        content = file.read()
        file.close()

    except:
        print("could not open file.")
        return

    stack = Stack()
    doctype_found = False
    html_found = False
    head_found = False
    body_found = False
    head_closed = False
    body_closed = False
    html_closed = False

    i = 0
    while i < len(content):
        char = content[i]
        line_number = content.count('\n', 0, i) + 1

        
        if char != '<':
            if not stack.is_empty() and stack.peek()[0] not in ("html", "head"):
                i += 1
                continue
            if char.isspace():
                i += 1
                continue
            print(f"Line {line_number}: Text outside permitted elements.")
            return

        
        if content.startswith("<!--", i):
            end = content.find("-->", i + 4)

            if end == -1:
                print(f"Line {line_number}: Unclosed comment.")
                return

            i = end + 3
            continue

        
        end = find_tag_end(content, i)

        if end == -1:
            print(f"Line {line_number}: Unfinished tag.")
            return

        tag = content[i + 1:end].strip()

        if not tag:
            print(f"Line {line_number}: Empty tag.")
            return

        
        if tag.lower().startswith("!doctype"):
            if tag.lower() != "!doctype html" or doctype_found or html_found:
                print(f"Line {line_number}: Invalid DOCTYPE declaration.")
                return

            doctype_found = True
            i = end + 1
            continue

        
        if not doctype_found:
            print(f"Line {line_number}: DOCTYPE must come before HTML.")
            return

        if tag.startswith("/"):
            tag_name = tag[1:].strip().lower()

            if tag_name in VOID_TAGS:
                print(f"Line {line_number}: Void tags cannot have closing tags.")
                return

            if not tag_name or len(tag_name.split()) != 1:
                print(f"Line {line_number}: Malformed closing tag.")
                return

            if not valid_tag_name(tag_name):
                print(f"Line {line_number}: Malformed closing tag.")
                return


            if stack.is_empty():
                print(f"Line {line_number}: Unexpected closing tag </{tag_name}>.")
                return

            open_tag, open_line = stack.pop()

            if open_tag != tag_name:
                print(f"Line {line_number}: Expected </{open_tag}>, found </{tag_name}>.")
                return

            if tag_name == "head":
                head_closed = True
            elif tag_name == "body":
                body_closed = True
            elif tag_name == "html":
                if not head_closed or not body_closed:
                    print(f"line {line_number}: HTML closed before HEAD and BODY")
                    return
                html_closed = True
        else:
            self_closing = tag.endswith("/")
            tag_content = tag[:-1].strip() if self_closing else tag
            if not tag_content:
                print(f"ine {line_number}: Malformed opening tag.")
                return

            tag_name = tag_content.split()[0].lower()
            if not valid_tag_name(tag_name):
                print(f"Line {line_number}: Malformed tag name.")
                return

            if html_closed:
                print(f"line {line_number}: Element after HTML root.")
                return

            if stack.is_empty() and tag_name != "html":
                print(f"Line {line_number}: Element outside HTML root")
                return

            if tag_name == "html":
                if html_found or not stack.is_empty():
                    print(f"line {line_number}: Invalid HTML root")
                    return
                html_found = True

            elif tag_name == "head":
                if not html_found or stack.is_empty() or stack.peek()[0] != "html" or head_found:
                    print(f"line {line_number}: Invalid HEAD position")
                    return
                head_found = True

            elif tag_name == "body":
                if not head_closed or stack.is_empty() or stack.peek()[0] != "html" or body_found:
                    print(f"line {line_number}: Invalid BODY position.")
                    return
                body_found = True

            elif not stack.is_empty() and stack.peek()[0] == "html":
                print(f"line {line_number}: Only HEAD and BODY are allowed inside HTML!")
                return

            if tag_name not in VOID_TAGS:
                if self_closing:
                    print(f"line {line_number}: Ordinary elements require closing tags.")
                    return
                stack.push((tag_name, line_number))
    
        i = end + 1
        

    if not stack.is_empty():
        open_tag, open_line = stack.pop()
        print(f"Line {open_line}: Unclosed tag <{open_tag}>")
        return

    if not doctype_found or not html_found or not head_found or not body_found or not head_closed or not body_closed or not html_closed:
        line_number = content.count('\n') + 1
        print(f"Line {line_number}: Invalid HTML document structure.")
        return

    print("Valid HTML under the assignment rules")

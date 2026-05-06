def bracket(s: str) -> bool:
    string = "(){}[]"
    new_string = ""
    for n in s:
        if n in string:
            new_string += n
        
    while '{}' in new_string or '[]' in new_string or '()' in new_string:
        new_string = new_string.replace('{}', "")
        new_string = new_string.replace('[]', "")
        new_string = new_string.replace('()', "")
        
    return  new_string == ""

import re
# regular expression python
import sys

# Define token types using regular expressions
# regular expressions

TOKENS = [
    ('KEYWORD', r'integer|if|else|endif|while|ret|get|put|function|bool|real|true|false'),
    ('OPERATOR', r'\+'),
    ('OPERATOR', r'-'),
    ('OPERATOR', r'\*'),
    ('OPERATOR', r'!='),
    ('OPERATOR', r'/'),
    ('OPERATOR', r'<='),
    ('OPERATOR', r'>'),
    ('OPERATOR', r'<'),
    ('OPERATOR', r'=>'),
    ('OPERATOR', r'='),
    ('SEPERATOR', r'#'),
    ('SEPERATOR', r'\('),
    ('SEPERATOR', r'\)'),
    ('SEPERATOR', r'\{'),
    ('SEPERATOR', r'\}'),
    ('SEPERATOR', r';'),
    ('SEPERATOR', r','),
]

# Regular expression pattern for whitespace and comments (ignored)
# looks inbetween backslash using [, * - opening of comment
# DOTALL - (problem) inbetween comments, would not get rid of whitespace
COMMENT = re.compile(r'\[\*(.*?)\*\]', re.DOTALL)

# Regular expression pattern for whitespace (ignored)
# ignore repeated spaces
IGNORED = re.compile(r'\s+')

# Function to ignore comments
# checks for comments within source, cuts off when comment == found
def ignore_comments(source_code):
    if not source_code.strip():
        return source_code
    comment_match = COMMENT.match(source_code)
    if comment_match:
        return source_code[comment_match.end():]
    return source_code

# Function to ignore whitespace
def ignore_whitespace(source_code):
    if not source_code.strip():
        return source_code
    match = IGNORED.match(source_code)
    if match:
        return source_code[match.end():]
    return source_code


# Function to tokenize identifiers

def tokenize_identifier(source_code):
    state = 'START'
    identifier = ''
    while state != 'END' and source_code:
        char = source_code[0]
        if char == ',' or char == ';' or char == '(' or char == ')' or char == '{' or char == '}':
            break
        # grab first letter
        if state == 'START':
            if char.isalpha():
            # check if alpha
                state = 'IN_IDENTIFIER'
            # ignore nums
                identifier += char
            else:
                state = 'END'
        elif state == 'IN_IDENTIFIER':
            if char.isalnum():
                identifier += char
            else:
                state = 'END'
        source_code = source_code[1:]
        # removes preceding letter
    if identifier[-1].isdigit():
        raise ValueError(f"Expecting letter after: {identifier[-1]}")
    return identifier, source_code




# Function to tokenize integers
def tokenize_int(source_code):
    state = 'IN_INT'
    int_value = ''
    while state != 'END' and source_code and source_code[0].isdigit():
        char = source_code[0]
        if state == 'IN_INT':
            if char.isdigit():
            # check if char is digit // first letter of string (num in this case)
                int_value += char
            else:
                state = 'END'
        source_code = source_code[1:]
    return int_value, source_code


# Function to tokenize real numbers
def tokenize_real(source_code):
    state = 'START'
    real_number = ''
    while state != 'END' and source_code:
        char = source_code[0]
        if state == 'START':
            if char.isdigit() or char == '.':
                state = 'IN_REAL'
                real_number += char
            else:
                state = 'END'
        elif state == 'IN_REAL':
            if char.isdigit():
                real_number += char
            elif char == '.' and '.' not in real_number:
                real_number += char
            else:
                state = 'END'
        source_code = source_code[1:]
    return real_number, source_code



# Function to tokenize the source code
def lexer(source_code):
    tokens = []
    source_code = source_code.lower()
    while source_code:
        # Ignore comments
        source_code = ignore_comments(source_code)
        #deletes from existing txt file

        # Ignore whitespace
        source_code = ignore_whitespace(source_code)
        while source_code:
            # Ignore comments
            source_code = ignore_comments(source_code)
            #deletes from existing txt file

            # Ignore whitespace
            source_code = ignore_whitespace(source_code)

            # Handle KEYWORD token
            if source_code[0].isalpha():
                keyword_match = re.match(r'[a-zA-Z]+', source_code)
                # match keyword start to a letter 
                if keyword_match:
                #if match is found
                    keyword = keyword_match.group()
                #group chars together - ex g, grab rest of keyword
                    if keyword in ['integer', 'if', 'else', 'endif', 'while', 'ret', 'get', 'put', 'function', 'bool', 'real', 'true', 'false']:
                #find in keywords        
                        tokens.append(('KEYWORD', keyword))
                        source_code = source_code[keyword_match.end():]
                        break
                # keyword is found (Token) - lexeme is ex get, in, if
                    else:
                        # If it's not a keyword, treat it as an identifier
                        identifier_match, source_code = tokenize_identifier(source_code)
                        tokens.append(('IDENTIFIER', identifier_match))
                        break
                #if not a keyword, run through ID
            source_code = ignore_comments(source_code)
            #deletes from existing txt file

            # Ignore whitespace
            source_code = ignore_whitespace(source_code)
            # Tokenize IDENTIFIER
            # could poss be removed, included for falllback
            if source_code and source_code[0].isalpha():
                identifier_match, source_code = tokenize_identifier(source_code)
                if identifier_match:
                    tokens.append(('IDENTIFIER', identifier_match))
                    break

            # called multiple times due to needing to remove whitespace/comments from the front
            source_code = ignore_comments(source_code)
            #deletes from existing txt file

            # Ignore whitespace
            source_code = ignore_whitespace(source_code)
            # Handle REAL token using FSM
            if source_code and source_code[0].isdigit():
                period_not_exist = True
                slate = ''
                while period_not_exist:
                    for letter in source_code:
                        if letter == ' ' or letter == '\n':
                            period_not_exist = False
                            break
                        slate+=letter

                    #print(slate)
                    if '.' in slate:
                        period_not_exist = False
                    break
                if '.' in slate:
                    real_match, source_code = tokenize_real(source_code)
                    if real_match:
                        tokens.append(('REAL', real_match))
                        break

            source_code = ignore_comments(source_code)
            #deletes from existing txt file

            # Ignore whitespace
            source_code = ignore_whitespace(source_code)

            # Handle INT token using FSM
            if source_code and source_code[0].isdigit():
                    int_match, source_code = tokenize_int(source_code)

                    if int_match:
                        tokens.append(('INTEGER', int_match))
                        break
            source_code = ignore_comments(source_code)
            #deletes from existing txt file

            # Ignore whitespace
            source_code = ignore_whitespace(source_code)

            # Try to match other token types

            # uses reg expressions, other than keyword: op and sep
            for token_type, pattern in TOKENS:
                match = re.match(pattern, source_code)
                if match:
                    token_value = match.group()
            # lets say theres a > followed b =, grab both
                    tokens.append((token_type, token_value))
                    source_code = source_code[match.end():]
                    break
            else:
                if source_code.strip():
                    # If no token matched, there's an error
                    raise ValueError(f"Unexpected character: {source_code[0]}")
                    # Ignore comments and whitespace between tokens
            if source_code and source_code[0].isspace():
                source_code = source_code[1:]

    return tokens

# Main program
if __name__ == "__main__":
    f = open(sys.argv[1],"r")
    source_code = f.read()
    f.close()
    tokens = lexer(source_code)

    # Create and open the output file
    with open("output.txt", "w") as output_file:
        for token_type, token_value in tokens:
            print(f"Token: {token_type}, Lexeme: {token_value}")
            output_file.write(f"Token: {token_type}, Lexeme: {token_value}\n")
    
    print("Tokens and lexemes written to output.txt")
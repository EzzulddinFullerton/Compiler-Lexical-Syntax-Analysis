#Object Code Generation
symbolTable = [{'addr': 0, 'id': "", 'type': ""} for _ in range(1000)]
currAddrSymbol = 0
offset = 7000

# Check Symbol Duplicate
def checkSymbol():
    for i in range(currAddrSymbol):
        if symbolTable[i]['id'] == symbolTable[currAddrSymbol]['id']:
            return True
    return False

def fillType(sort):
    for i in range(currAddrSymbol - 1, -1, -1):
        if symbolTable[i]['type'] == "":
            symbolTable[i]['type'] = sort
        else:
            break

# Instruction Table
instructionTable = [{'addr': 0, 'op': "", 'oprnd': ""} for _ in range(1000)]
currAddrInstruction = 0

def gen_instr(op, oprnd = ""):
    global currAddrInstruction
    instructionTable[currAddrInstruction]['addr'] = currAddrInstruction + 1
    instructionTable[currAddrInstruction]['op'] = op
    instructionTable[currAddrInstruction]['oprnd'] = oprnd
    currAddrInstruction += 1

def get_address(symbol):
    for i in range(currAddrSymbol):
        if symbolTable[i]['id'] == symbol:
            return symbolTable[i]['addr']
    return -1

missing_address = [0 for _ in range(50)]
currAddrMissing = -1

def push_jumpstack(address):
    global currAddrMissing
    currAddrMissing += 1
    missing_address[currAddrMissing] = address

def pop_jumpstack(address):
    global currAddrMissing
    instructionTable[missing_address[currAddrMissing]]['oprnd'] = str(address)
    currAddrMissing -= 1




#Global Variables
debug = True
printFile = True

tokens = []
lexemes = []

with open('output.txt', 'r') as f:
    lines = f.readlines()

for line in lines:
    if line.startswith('Token:'):
        _, token, _, lexeme = line.split()
        tokens.append(token[:-1])  # remove trailing comma
        lexemes.append(lexeme)

def print_file(message):
    with open('syntax_output.txt', 'a', encoding='utf-8') as output_file:
        output_file.write(message + '\n')



def lexer():
    global tok, lex
    try:
        if len(tokens) == 0:
            return 0
        tok = tokens.pop(0)
        lex = lexemes.pop(0)
    except StopIteration:
        return 1
    return 0

# R1
def rat23():
    lexer()
    if debug: print("\t<Rat23F> -> <Opt Function Definitions> # <Opt Declaration List> <Statement List> #")
    if printFile: print_file("\t<Rat23F> -> <Opt Function Definitions> # <Opt Declaration List> <Statement List> #")
    error_code = optFunctionDef()
    if error_code != 0:
        return error_code
    if lex == "#":
        if debug: print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
    else:
        print("\n\n Error: Separator '#' Expected in between Opt Function Definitions and Opt Declaration List")
        if printFile: print_file("\n\n Error: Separator '#' Expected in between Opt Function Definitions and Opt Declaration List")
        return 1
    error_code = optDeclarationList()
    if error_code != 0:
        return error_code
    error_code = statementList()
    if error_code != 0:
        return error_code
    if lex == "#":
        if debug: print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        return lexer()
    else:
        print("\n\n Error: Separator '#' Expected after Statement List")
        if printFile: print_file("\n\n Error: Separator '#' Expected after Statement List")
        return 1

# R2
def optFunctionDef():
    if debug:
        print("\t<Opt Function Definitions> -> <Function Definitions> | <Empty>")
    if printFile: print_file("\t<Opt Function Definitions> -> <Function Definitions> | <Empty>")
    if lex != "#":
        return funcDef()
    else:
        return empty()

# R3
def funcDef():
    if debug: print("\t<Function Definitions> -> <Function> <Function Definitions Prime>")
    if printFile: print_file("\t<Function Definitions> -> <Function> <Function Definitions Prime>")
    error_code = fun()
    if error_code != 0:
        return error_code
    return funcDefPrime()

# R4
def funcDefPrime():
    if debug: print("\t<Function Definitions Prime> -> <Function Definitions> | <Empty>`")
    if printFile: print_file("\t<Function Definitions Prime> -> <Function Definitions> | <Empty>`")
    if lex == "function":
        return funcDef()
    return empty()

# R5
def fun():
    if debug:
        print("\t<Function> -> function <Identifier> (<Opt Parameter List>) <Opt Declaration List> <Body>")
    if printFile: print_file("\t<Function> -> function <Identifier> (<Opt Parameter List>) <Opt Declaration List> <Body>")
    if lex == "function":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
    else:
        print("\n\n Error: Keyword 'Function' Expected")
        if printFile: print_file("\n\n Error: Keyword 'Function' Expected")
        return -1
    if tok == "IDENTIFIER":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
    else:
        print("\n\n Error: Identifier Expected")
        if printFile: print_file("\n\n Error: Identifier Expected")
        return -1
    if lex == "(":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
    else:
        print("\n\n Error: Separator '(' Expected")
        if printFile: print_file("\n\n Error: Separator '(' Expected")
        return -1
    error_code = optParameterList()
    if error_code != 0:
        return error_code
    if lex == ")":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
    else:
        print("\n\n Error: Separator ')' Expected")
        if printFile: print_file("\n\n Error: Separator ')' Expected")
        return -1
    error_code = optDeclarationList()
    if error_code != 0:
        return error_code
    return body()


# R6
def optParameterList():
    if debug: print("\t<Opt Parameter List> -> <Parameter List> | <Empty>")
    if printFile: print_file("\t<Opt Parameter List> -> <Parameter List> | <Empty>")
    if lex == ")":
        return empty()
    else:
        return parameterList()

# R7
def parameterList():
    if debug: print("\t<Parameter List> -> <Parameter> <Parameter List Prime>")
    if printFile: print_file("\t<Parameter List> -> <Parameter> <Parameter List Prime>")
    error_code = parameter()
    if error_code != 0:
        return error_code
    return parameterListPrime()

# R8
def parameterListPrime():
    if debug: print("\t<Parameter List Prime> -> , <Parameter List> | <Empty>`")
    if printFile: print_file("\t<Parameter List Prime> -> , <Parameter List> | <Empty>`")
    if lex == ",":
        lexer()
        return parameterList()
    return empty()

# R9
def parameter():
    if debug: print("\t<Parameter> -> <IDs> <Qualifier>")
    if printFile: print_file("\t<Parameter> -> <IDs> <Qualifier>")
    error_code = ids(0)
    if error_code != 0:
        return error_code
    return qualifier()

# R10
def qualifier():
    if debug: print("\t<Qualifier> -> integer | bool | real")
    if printFile: print_file("\t<Qualifier> -> integer | bool | real")
    if lex in ["integer", "bool", "real"]:
        if debug: print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        if lex == "integer":
            lexer()
            return 0
        if lex == "real":
            lexer()
            return 1
        if lex == "bool":
            lexer()
            return 2
    else:
        print("\n\n Error: Keyword: (integer | bool | real) Expected")
        if printFile: print_file("\n\n Error: Keyword: (integer | bool | real) Expected")
        return -1

# R11
def body():
    if debug:
        print("\t<Body> -> {<Statement List>}")
    if printFile: print_file("\t<Body> -> {<Statement List>}")
    error_code = 0
    if lex == "{":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
    else:
        print("\n\n Error: Separator '{' Expected")
        if printFile: print_file("\n\n Error: Separator '{' Expected")
        return -1
    error_code = statementList()
    if error_code != 0:
        return error_code
    if lex == "}":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
    else:
        print("\n\n Error: Separator '}' Expected")
        if printFile: print_file("\n\n Error: Separator '}' Expected")
        return -1
    return error_code

# R12
def optDeclarationList():
    if debug:
        print("\t<Opt Declaration List> -> <Declaration List> | <Empty>")
    if printFile: print_file("\t<Opt Declaration List> -> <Declaration List> | <Empty>")
    error_code = 0
    if lex in ["bool", "real", "integer"]:
        error_code = declarationList()
    else:
        error_code = empty()
    return error_code

# R13
def declarationList():
    if debug:
        print("\t<Declaration List> -> <Declaration> ; <DeclarationList Prime>")
    if printFile: print_file("\t<Declaration List> -> <Declaration> ; <DeclarationList Prime>")
    error_code = declaration()
    if error_code != 0:
        return error_code
    if lex == ";":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}") 
        lexer()
        return statementList()
    else:
        print("\n\n Error: Separator ';' Expected")
        if printFile: print_file("\n\n Error: Separator ';' Expected")
        return -1

# R14
def declarationListPrime():
    if debug:
        print("\t<DeclarationList Prime> -> <Declaration List> | <Empty>")
    if printFile: print_file("\t<DeclarationList Prime> -> <Declaration List> | <Empty>")
    if lex in ["#", "{"]:
        return empty()
    return declarationList()

# R15
def declaration():
    if debug:
        print("\t<Declaration> -> <Qualifier> <IDs>")
    if printFile: print_file("\t<Declaration> -> <Qualifier> <IDs>")
    error_code = qualifier()  # int = 0, real = 1, bool = 2
    if error_code < 0 or error_code > 3:
        return error_code
    t = error_code
    error_code = ids(1)
    # Fill in the data type.
    if t == 0:
        fillType("Integer")
    elif t == 1:
        fillType("Real")
    elif t == 2:
        fillType("Bool")
    else:
        return error_code
    return error_code

#R16
def ids(declare = 0):
    global currAddrSymbol
    if debug:
        print("\t<ID> -> <Identifier> <IdentifierPrime>")
    if tok == "IDENTIFIER":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if declare == 1:
            symbolTable[currAddrSymbol]['id'] = lex
            symbolTable[currAddrSymbol]['addr'] = offset + currAddrSymbol
            currAddrSymbol += 1
        if checkSymbol():
            print(f"Repeat Declaration of {lex}")
            return 10
        lexer()
    else:
        print("\n\nError: Identifier Expected")
        return -1
    return idsPrime(declare)
    
#R17
def idsPrime(declare):
    if debug:
        print("\t<IDsPrime> -> ,<ID> | <Empty>")
    if printFile: print_file("\t<IDsPrime> -> ,<ID> | <Empty>")
    
    if lex == ",":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
        return ids(declare)
    else:
        return empty()


#R18
def statementList():
    if debug:
        print("\t<Statement List> -> <Statement> <Statement List Prime>")
    if printFile: print_file("\t<Statement List> -> <Statement> <Statement List Prime>")
    error_code = statement()
    
    if error_code != 0:
        return error_code
    
    return statementListPrime()

#R19
def statementListPrime():
    if debug:
        print("\t<Statement ListPrime> -> <Statement List> | <Empty>")
    if printFile: print_file("\t<Statement ListPrime> -> <Statement List> | <Empty>")
    
    if lex == "{" or lex == "if" or lex == "ret" or lex == "put" or lex == "get" or lex == "while" or tok == "IDENTIFIER":
        statementList()
    
    return empty()

#R20
def statement():
    error_code = 0
    if lex == "if":
        if debug:
            print("\t<Statement> -> <If>")
        if printFile: print_file("\t<Statement> -> <If>")
        error_code = ifState()
    elif lex == "ret":
        if debug:
            print("\t<Statement> -> <Return>")
        if printFile: print_file("\t<Statement> -> <Return>")
        error_code = Return()
    elif lex == "put":
        if debug:
            print("\t<Statement> -> <Print>")
        if printFile: print_file("\t<Statement> -> <Print>")
        error_code = Print()
    elif lex == "get":
        if debug:
            print("\t<Statement> -> <Scan>")
        if printFile: print_file("\t<Statement> -> <Scan>")
        error_code = Scan()
    elif lex == "while":
        if debug:
            print("\t<Statement> -> <While>")
        if printFile: print_file("\t<Statement> -> <While>")
        error_code = While()
    elif lex == "{":
        if debug:
            print("\t<Statement> -> <Compound>")
        if printFile: print_file("\t<Statement> -> <Compound>")
        error_code = compound()
    elif tok == "IDENTIFIER":
        if debug:
            print("\t<Statement> -> <Identifier>")
        if printFile: print_file("\t<Statement> -> <Identifier>")
        error_code = assign()
    elif lex == "#":
        return 0
    else:
        print("\n\n Error: Statement Expected, No Statement found")
        if printFile: print_file("\n\n Error: Statement Expected, No Statement found")
        return -1
    
    return error_code

#R21
def compound():
    if debug:
        print("\t<Compound> -> {<Statement List>}")
    if printFile: print_file("\t<Compound> -> {<Statement List>}")
    
    if lex == "{":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
    else:
        print("\n\n Error: Separator '{' Expected")
        if printFile: print_file("\n\n Error: Separator '{' Expected")
        return -1
    
    error_code = statementList()
    
    if error_code != 0:
        return error_code
    
    if lex == "}":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
    else:
        print("\n\n Error: Separator '}' Expected")
        if printFile: print_file("\n\n Error: Separator '}' Expected")
        return -1
    
    return error_code

#R22
def assign():
    save = ""
    if debug:
        print("\t<Assign> -> <Identifier> = <Expression>")
    if printFile: print_file("\t<Assign> -> <Identifier> = <Expression>")
    
    if tok == "IDENTIFIER":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        save = lex
        lexer()
    else:
        print("\n\n Error: Identifier Expected")
        if printFile: print_file("\n\n Error: Identifier Expected")
        return -1
    
    if lex == "=":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
    else:
        print("\n\n Error: Operator '=' Expected")
        if printFile: print_file("\n\n Error: Operator '=' Expected")
        return -1
    
    error_code = expression()
    if error_code != 0:
        return error_code
    
    if lex == ";":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
        address = get_address(save)
        if address == -1:
            print(f"Variable {save} not declared")
            return -1
        gen_instr("POPM", str(address))

    else:
        print("\n\n Error: Separator ';' Expected")
        if printFile: print_file("\n\n Error: Separator ';' Expected")
        return -1
    
    return error_code

#R23
def ifState():
    if debug:
        print("\t<If> -> if (<Condition>) <Statement> <If Prime>")
    if printFile: print_file("\t<If> -> if (<Condition>) <Statement> <If Prime>")
    
    if lex == "if":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
    else:
        print("\n\n Error: Keyword 'if' Expected")
        if printFile: print_file("\n\n Error: Keyword 'if' Expected")
        return -1
    
    if lex == "(":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
    else:
        print("\n\n Error: Separator '(' Expected")
        if printFile: print_file("\n\n Error: Separator '(' Expected")
        return -1
    
    error_code = condition()
    if error_code != 0:
        return error_code
    
    if lex == ")":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
    else:
        print("\n\n Error: Separator ')' Expected")
        if printFile: print_file("\n\n Error: Separator ')' Expected")
        return -1
    
    error_code = statement()
    if error_code != 0:
        return error_code
    
    return ifPrime()

#R24
def ifPrime():
    if lex == "endif":
        if debug:
            print("\t<IfPrime> -> endif")
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile:
            print_file("\t<IfPrime> -> endif")
            print_file(f"Token: {tok}\t\tLexeme: {lex}")
        gen_instr("LABEL")
        pop_jumpstack(currAddrInstruction)
        lexer()
        return 0
    elif lex == "else":
        if debug:
            print("\t<IfPrime> -> else <Statement> endif")
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile:
            print_file("\t<IfPrime> -> else <Statement> endif")
            print_file(f"Token: {tok}\t\tLexeme: {lex}")
        gen_instr("JUMP")
        gen_instr("LABEL")
        pop_jumpstack(currAddrInstruction)
        push_jumpstack(currAddrInstruction - 2)
        lexer()
        statement()
        if lex == "endif":
            if debug:
                print(f"Token: {tok}\t\tLexeme: {lex}")
            if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
            lexer()
            gen_instr("LABEL")
            pop_jumpstack(currAddrInstruction)
            return 0
        else:
            print("\n\n Error: Keyword 'endif' Expected")
            if printFile: print_file("\n\n Error: Keyword 'endif' Expected")
            return -1
    else:
        print("\n\n Error: Keyword 'endif' or 'else' Expected")
        if printFile: print_file("\n\n Error: Keyword 'endif' or 'else' Expected")
        return -1

#R25
def Return():
    if debug:
        print("\t<Return> -> ret ; | ret <Expression> ;")
    if printFile: print_file("\t<Return> -> ret ; | ret <Expression> ;")
    error_code = 0
    
    if lex == "ret":
        if debug:
            print("Token: {}\t\tLexeme: {}".format(tok, lex))
        if printFile: print_file("Token: {}\t\tLexeme: {}".format(tok, lex))
        lexer()
    else:
        print("\n\n Error: Keyword 'return' Expected")
        if printFile: print_file("\n\n Error: Keyword 'return' Expected")
        return -1
    
    if lex != ";":
        error_code = expression()
        if error_code != 0:
            return error_code
    
    if lex == ";":
        if debug:
            print("Token: {}\t\tLexeme: {}".format(tok, lex))
        if printFile: print_file("Token: {}\t\tLexeme: {}".format(tok, lex))
        lexer()
        return 0
    else:
        print("\n\n Error: Separator ';' Expected")
        if printFile: print_file("\n\n Error: Separator ';' Expected")
        return -1

#R26
def Print():
    if debug:
        print("\t<Print> -> put ( <Expression>);")
    if printFile: print_file("\t<Print> -> put ( <Expression>);")
    
    if lex == "put":
        if debug:
            print("Token: {}\t\tLexeme: {}".format(tok, lex))
        if printFile: print_file("Token: {}\t\tLexeme: {}".format(tok, lex))
        lexer()
    else:
        print("\n\n Error: Keyword 'put' Expected")
        if printFile: print_file("\n\n Error: Keyword 'put' Expected")
        return -1
    
    if lex == "(":
        if debug:
            print("Token: {}\t\tLexeme: {}".format(tok, lex))
        if printFile: print_file("Token: {}\t\tLexeme: {}".format(tok, lex))
        lexer()
    else:
        print("\n\n Error: Separator '(' Expected")
        if printFile: print_file("\n\n Error: Separator '(' Expected")
        return -1
    
    error_code = expression()
    if error_code != 0:
        return error_code
    
    if lex == ")":
        if debug:
            print("Token: {}\t\tLexeme: {}".format(tok, lex))
        if printFile: print_file("Token: {}\t\tLexeme: {}".format(tok, lex))
        lexer()
    else:
        print("\n\n Error: Separator ')' Expected")
        if printFile: print_file("\n\n Error: Separator ')' Expected")
        return -1
    gen_instr("STDOUT")
    if lex == ";":
        if debug:
            print("Token: {}\t\tLexeme: {}".format(tok, lex))
        if printFile: print_file("Token: {}\t\tLexeme: {}".format(tok, lex))
        lexer()
    else:
        print("\n\n Error: Separator ';' Expected")
        if printFile: print_file("\n\n Error: Separator ';' Expected")
        return -1
    return error_code

#R27
def Scan():
    if debug:
        print("\t<Scan> -> get ( <IDs> )")
    if printFile: print_file("\t<Scan> -> get ( <IDs> )")
    
    if lex == "get":
        if debug:
            print("Token: {}\t\tLexeme: {}".format(tok, lex))
        if printFile: print_file("Token: {}\t\tLexeme: {}".format(tok, lex))
        lexer()
    else:
        print("\n\n Error: Keyword 'get' Expected")
        if printFile: print_file("\n\n Error: Keyword 'get' Expected")
        return -1
    gen_instr("STDIN")
    if lex == "(":
        if debug:
            print("Token: {}\t\tLexeme: {}".format(tok, lex))
        if printFile: print_file("Token: {}\t\tLexeme: {}".format(tok, lex))
        lexer()
    else:
        print("\n\n Error: Separator '(' Expected")
        if printFile: print_file("\n\n Error: Separator '(' Expected")
        return -1
    save = lex
    error_code = ids(0)
    if error_code != 0:
        return error_code
    
    if lex == ")":
        if debug:
            print("Token: {}\t\tLexeme: {}".format(tok, lex))
        if printFile: print_file("Token: {}\t\tLexeme: {}".format(tok, lex))
        lexer()
    else:
        print("\n\n Error: Separator ')' Expected")
        if printFile: print_file("\n\n Error: Separator ')' Expected")
        return -1
    address = get_address(save)
    if address == -1:
        print("\n\n Error: Variable '{}' not declared".format(save))
        if printFile: print_file("\n\n Error: Variable '{}' not declared".format(save))
        return -1
    gen_instr("POPM", str(address))
    if lex == ";":
        if debug:
            print("Token: {}\t\tLexeme: {}".format(tok, lex))
        if printFile: print_file("Token: {}\t\tLexeme: {}".format(tok, lex))
        lexer()
    else:
        print("\n\n Error: Separator ';' Expected")
        if printFile: print_file("\n\n Error: Separator ';' Expected")
        return -1
    
    return error_code

#R28
def While():
    if debug:
        print("\t<While> -> while ( <Condition> ) <Statement>")
    if printFile: print_file("\t<While> -> while ( <Condition> ) <Statement>")
    
    if lex == "while":
        if debug:
            print("Token: {}\t\tLexeme: {}".format(tok, lex))
        if printFile: print_file("Token: {}\t\tLexeme: {}".format(tok, lex))
        gen_instr("LABEL")
        start_address = currAddrInstruction
        lexer()
    else:
        print("\n\n Error: Keyword 'while' Expected")
        if printFile: print_file("\n\n Error: Keyword 'while' Expected")
        return -1
    
    if lex == "(":
        if debug:
            print("Token: {}\t\tLexeme: {}".format(tok, lex))
        if printFile: print_file("Token: {}\t\tLexeme: {}".format(tok, lex))
        lexer()
    else:
        print("\n\n Error: Separator '(' Expected")
        if printFile: print_file("\n\n Error: Separator '(' Expected")
        return -1
    
    error_code = condition()
    if error_code != 0:
        return error_code
    
    if lex == ")":
        if debug:
            print("Token: {}\t\tLexeme: {}".format(tok, lex))
        if printFile: print_file("Token: {}\t\tLexeme: {}".format(tok, lex))
        lexer()
    else:
        print("\n\n Error: Separator ')' Expected")
        if printFile: print_file("\n\n Error: Separator ')' Expected")
        return -1
    
    error_code = statement()
    if error_code != 0:
        return error_code
    print("debug: {}".format(start_address))
    gen_instr("JUMP", str(start_address))
    pop_jumpstack(currAddrInstruction + 1)
    return error_code

#R29
def condition():
    if debug:
        print("\t<Condition> -> <Expression> <Relop> <Expression>")
    if printFile: print_file("\t<Condition> -> <Expression> <Relop> <Expression>")
    
    error_code = expression()
    if error_code != 0:
        return error_code
    
    save = lex
    error_code = relop()
    if error_code != 0:
        return error_code
    
    error_code = expression()
    if save == "==":
        gen_instr("EQU")
    elif save == "!=":
        gen_instr("NEQ")
    elif save == ">":
        gen_instr("GRT")
    elif save == "<":
        gen_instr("LES")
    elif save == "<=":
        gen_instr("LEQ")
    elif save == "=>":
        gen_instr("GEQ")
    push_jumpstack(currAddrInstruction)
    gen_instr("JUMPZ")
    return error_code
    
# R30
def relop():
    if lex in ["==", "!=", ">", "<", "<=", "=>"]:
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
        return 0
    else:
        print("\n\n Error: Operator Expected for Condition")
        return -1

# R31
def expression():
    if debug:
        print("\t<Expression> -> <Term> <expression Prime>")
    if printFile: print_file("\t<Expression> -> <Term> <expression Prime>")
    error_code = term()
    if error_code != 0:
        return error_code
    return expressionPrime()

# R32
def expressionPrime():
    if debug:
        print("\t<Expression Prime> -> + <Term> <Expression Prime> | - <Term> <Expression Prime> | <Empty>")
    if printFile: print_file("\t<Expression Prime> -> + <Term> <Expression Prime> | - <Term> <Expression Prime> | <Empty>")
    if lex in ["+"]:
        lexer()
        sort = True
    elif lex in ["-"]:
        lexer()
        sort = False
    else:
        return empty()
    
    error_code = term()
    if error_code != 0:
        return error_code
    if sort:
        gen_instr("ADD")
    else:
        gen_instr("SUB")
    return expressionPrime()

# R33
def term():
    if debug:
        print("\t<Term> -> <Factor> <termPrime>")
    if printFile: print_file("\t<Term> -> <Factor> <termPrime>")
    error_code = factor()
    if error_code != 0:
        return error_code
    return termPrime()

# R34
def termPrime():
    if debug:
        print("\t<TermPrime> -> * <Factor> <TermPrime> | / <Factor> <TermPrime> | <Empty>`")
    if printFile: print_file("\t<TermPrime> -> * <Factor> <TermPrime> | / <Factor> <TermPrime> | <Empty>")
    if lex == "*":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
        sort = True
    elif lex == "/":
        if debug:
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
        sort = False
    else:
        return empty()
    error_code = factor()
    if error_code != 0:
        return error_code
    if sort:
        gen_instr("MUL")
    else:
        gen_instr("DIV")
    return termPrime()

# R35
def factor():
    negative = False
    if debug:
        print("\t<Factor> -> - <Primary> | <Primary>")
    if printFile: print_file("\t<Factor> -> - <Primary> | <Primary>")
    if lex == "-":
        lexer()
        negative = True
    error_code = primary()
    if negative:
        gen_instr("PUSHI", "- 1")
        gen_instr("MUL")
    return error_code

# R36
def primary():
    if lex == "true":
        if debug:
            print("\t<Primary> -> true")
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile:
            print_file("\t<Primary> -> true")
            print_file(f"Token: {tok}\t\tLexeme: {lex}")
            gen_instr("PUSHI", "1")
        lexer()
    elif lex == "false":
        if debug:
            print("\t<Primary> -> false")
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile:
            print_file("\t<Primary> -> false")
            print_file(f"Token: {tok}\t\tLexeme: {lex}")
            gen_instr("PUSHI", "0")
        lexer()
    elif tok == "IDENTIFIER":
        save = lex
        if debug:
            print("\t<Primary> -> <Identifier>")
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile:
            print_file("\t<Primary> -> <Identifier>")
            print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
        if lex == "(":
            if debug:
                print(" (<IDs>)")
                print(f"Token: {tok}\t\tLexeme: {lex}")
            if printFile:
                print_file(" (<IDs>)")
                print_file(f"Token: {tok}\t\tLexeme: {lex}")
            lexer()
            error_code = ids(0)
            if error_code != 0:
                return error_code
            if lex == ")":
                if debug:
                    print(f"Token: {tok}\t\tLexeme: {lex}")
                if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
                lexer()
            else:
                print("\n\n Error: Separator ')' Expected")
                if printFile: print_file("\n\n Error: Separator ')' Expected")
                return -1
            return 0
        else:
            address = get_address(save)
            if address == -1:
                print("\n\n Error: Variable '{}' was not declared".format(save))
                if printFile: print_file("\n\n Error: Variable '{}' was not declared".format(save))
                return -1
            gen_instr("PUSHM", str(address))
        if debug:
            print()
    elif tok == "INTEGER":
        if debug:
            print("\t<Primary> -> <Integer>")
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile:
            print_file("\t<Primary> -> <Integer>")
            print_file(f"Token: {tok}\t\tLexeme: {lex}")
        gen_instr("PUSHI", lex)
        lexer()
    elif tok == "REAL":
        if debug:
            print("\t<Primary> -> <Real>")
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile:
            print_file("\t<Primary> -> <Real>")
            print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
    elif lex == "(":
        if debug:
            print("\t<Primary> -> (<Expression>)")
            print(f"Token: {tok}\t\tLexeme: {lex}")
        if printFile:
            print_file("\t<Primary> -> (<Expression>)")
            print_file(f"Token: {tok}\t\tLexeme: {lex}")
        lexer()
        error_code = expression()
        if error_code != 0:
            return error_code
        if lex == ")":
            if debug:
                print(f"Token: {tok}\t\tLexeme: {lex}")
            if printFile: print_file(f"Token: {tok}\t\tLexeme: {lex}")
            lexer()
        else:
            print("\n\n Error: Separator ')' Expected")
            if printFile: print_file("\n\n Error: Separator ')' Expected")
            return -1
    else:
        print("\n\n Error: Primary Expected")
        if printFile: print_file("\n\n Error: Primary Expected")
        return -1
    return 0

# R37
def empty():
    if debug:
        print("\t<Empty> -> ε")
    if printFile: print_file("\t<Empty> -> ε")
    return 0

# Main program
if __name__ == "__main__":
    error_code = rat23()
    if error_code == 0:
        print("\n\n Syntax Analysis Completed")
    else:
        print(f"\tFound '{lex}' Instead")
        print(f"Error Occured, Error Code = {error_code}")

    print("Symbol Table\nIdentifier\tMemoryLocation\tType")
    for i in range(currAddrSymbol):
        print(f"{symbolTable[i]['id']}\t\t{symbolTable[i]['addr']}\t\t{symbolTable[i]['type']}")

    print("\nObject Code Table\nAddress\tOp\tOprnd")
    for i in range(currAddrInstruction):
        print(f"{instructionTable[i]['addr']}\t\t{instructionTable[i]['op']}\t\t{instructionTable[i]['oprnd']}")

    exit()
# COMP 340 - Parser HW
# Student: [Ryan McGonagle]

class TreeNode:
    """A node in the arithmetic expression tree."""
    def __init__(self, token):
        # Lexer tokens are stored as (value, type).
        self.value = token[0]
        self.token = token[1]
        self.left = None
        self.right = None


def getPrecedence(op):
    """Return the precedence of an arithmetic operator."""
    opType = op.token if isinstance(op, TreeNode) else op[1]
    if opType in ('PLUS', 'MINUS'):
        return 1
    if opType in ('MULTI', 'DIVISION'):
        return 2
    return 0


class Parser:
    def __init__(self, srclist):
        self.srclist = srclist
        self.position = 0

    def current(self):
        if self.position < len(self.srclist):
            return self.srclist[self.position]
        return None

    def consume(self, expected=None):
        token = self.current()
        if token is None:
            raise ValueError('Unexpected end of expression')
        if expected is not None and token[1] != expected:
            raise ValueError(f"Expected {expected}, found {token[1]}")
        self.position += 1
        return token

    def parsePrimary(self):
        token = self.current()
        if token is None:
            raise ValueError('Expected a number or parenthesized expression')

        # Represent a negative expression as 0 - expression,
        # matching the required homework output.
        if token[1] == 'MINUS':
            self.consume('MINUS')
            zeroNode = TreeNode(('0', 'NUMBER'))
            minusNode = TreeNode(('-', 'MINUS'))
            minusNode.left = zeroNode
            minusNode.right = self.parseExpression(3)
            return minusNode

        if token[1] == 'NUMBER':
            return TreeNode(self.consume('NUMBER'))

        if token[1] == 'LPAREN':
            self.consume('LPAREN')
            node = self.parseExpression(1)
            self.consume('RPAREN')
            return node

        raise ValueError(f"Unexpected token: {token[0]!r}")

    def parseExpression(self, minPrecedence=1):
        # Recursively build the left and right sides of the expression tree.
        leftTree = self.parsePrimary()

        while self.current() is not None:
            opToken = self.current()
            if opToken[1] not in ('PLUS', 'MINUS', 'MULTI', 'DIVISION'):
                break

            op = TreeNode(opToken)
            curPrecedence = getPrecedence(op)

            if curPrecedence < minPrecedence:
                break

            self.consume()
            # Using precedence + 1 makes operators left-associative.
            rightTree = self.parseExpression(curPrecedence + 1)
            op.left = leftTree
            op.right = rightTree
            leftTree = op

        return leftTree


def parseEx(srclist, p=1):
    """Build and return an expression tree from lexer tokens."""
    parser = Parser(srclist)
    root = parser.parseExpression(p)

    if parser.current() is not None:
        raise ValueError(f"Unexpected token: {parser.current()[0]!r}")

    return root


def printTree(treeRoot):
    """Print the expression tree in the homework's parenthesized format."""
    if treeRoot.token == 'NUMBER':
        print(treeRoot.value, end='')
    else:
        print('(', end='')
        printTree(treeRoot.left)
        if treeRoot.token == 'MINUS':
            # The assignment's negative-number examples omit spaces around '-'.
            print(treeRoot.value, end='')
        else:
            print(f' {treeRoot.value} ', end='')
        printTree(treeRoot.right)
        print(')', end='')

# COMP 340 - Parser HW
# Student: [Ryan McGonagle]

import lexer
import parserEx


# All nine test cases from Parser_HW.docx.
testCases = [
    '1*(2+5)',
    '(1+2)*5+4',
    '23*((1+5)*33)',
    '24',
    '125',
    '-5',
    '- -5',
    '-(-5)',
    '1+2*5+15',
]

for srcCode in testCases:
    print('Input: ', srcCode)
    tokSeq = lexer.tokenize(srcCode)
    rootNode = parserEx.parseEx(tokSeq)
    print('Output: ', end='')
    parserEx.printTree(rootNode)
    print('\n')

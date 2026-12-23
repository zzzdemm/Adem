def precedence(operator):
    if operator == '+' or operator == '-':
        return 1
    if operator == '*' or operator == '/':
        return 2
    if operator == '^':
        return 3
    return 0


def infix_to_postfix(expression):
    stack = []
    postfix = []

    for character in expression:
        if character.isalnum():
            postfix.append(character)

        elif character == '(':
            stack.append(character)

        elif character == ')':
            while stack and stack[-1] != '(':
                postfix.append(stack.pop())

            if stack:
                stack.pop()

        else:
            while (
                stack
                and stack[-1] != '('
                and precedence(stack[-1]) >= precedence(character)
            ):
                postfix.append(stack.pop())

            stack.append(character)

    while stack:
        postfix.append(stack.pop())

    return ' '.join(postfix)
from flask import Flask, render_template, request, session
import smtplib
import os
from email.message import EmailMessage
from linkedlist import LinkedList
from stack import Stack
from infix_postfix import infix_to_postfix
from queue import Queue
from searching import linear_search, binary_search
from binarytree import BinaryTree

app = Flask(__name__)
app.secret_key = "sorting_key"

linked_list = LinkedList()
stack = Stack()
queue = Queue()
binary_tree = BinaryTree()

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/profile')
def profile():
    return render_template('profile.html')


@app.route('/works')
def works_page():
    return render_template('works.html')


@app.route('/works/stack', methods=['GET', 'POST'])
def stack_page():
    peek_result = None

    if request.method == 'POST':
        action = request.form.get('action')

        if action == 'push':
            data = request.form.get('data', '')
            if data:
                stack.push(data)

        elif action == 'pop':
            stack.pop()

        elif action == 'peek':
            peek_result = stack.peek()

    result = stack.display()

    return render_template(
        'stack.html',
        result=result,
        peek_result=peek_result
    )


@app.route('/works/infix-postfix', methods=['GET', 'POST'])
def infix_postfix_page():
    result = None

    if request.method == 'POST':
        expression = request.form.get('expression', '')

        if expression:
            result = infix_to_postfix(expression)

    return render_template('infix_postfix.html', result=result)


@app.route('/works/touppercase', methods=['GET', 'POST'])
def works():
    result = None

    if request.method == 'POST':
        input_string = request.form.get('inputString', '')
        result = input_string.upper()

    return render_template('touppercase.html', result=result)


@app.route('/works/area/circle', methods=['GET', 'POST'])
def acircle():
    result = None

    if request.method == 'POST':
        radius = request.form.get('radius', '')
        result = int(radius) * 3.14 * int(radius)

    return render_template('circle.html', result=result)


@app.route('/works/area/triangle', methods=['GET', 'POST'])
def atriangle():
    result = None

    if request.method == 'POST':
        base = request.form.get('base', '')
        height = request.form.get('height', '')
        result = 0.5 * int(base) * int(height)

    return render_template('triangle.html', result=result)


@app.route('/works/sorting', methods=['GET', 'POST'])
def sorting_page():
    steps = []
    input_numbers = ''
    error = None

    if request.method == 'POST':
        input_numbers = request.form.get('numbers_input', '')

        try:
            numbers = [
                int(x.strip())
                for x in input_numbers.split(',')
                if x.strip() != ''
            ]

            if not numbers or len(numbers) > 12 or any(x <= 0 for x in numbers):
                error = "Enter 1 to 12 positive whole numbers."

            else:
                array = numbers.copy()

                steps.append({
                    'array': array.copy(),
                    'compare': [],
                    'swapped': False
                })

                for i in range(len(array) - 1):
                    for j in range(len(array) - i - 1):

                        swapped = False

                        if array[j] > array[j + 1]:
                            array[j], array[j + 1] = array[j + 1], array[j]
                            swapped = True

                        steps.append({
                            'array': array.copy(),
                            'compare': [j, j + 1],
                            'swapped': swapped
                        })

        except ValueError:
            error = "Please enter valid whole numbers."

    return render_template(
        'sorting.html',
        steps=steps,
        input_numbers=input_numbers,
        error=error
    )



@app.route('/works/linkedlist', methods=['GET', 'POST'])
def linkedlist():
    peek_result = None

    if request.method == 'POST':
        action = request.form.get('action')

        if action == 'add':
            data = request.form.get('data', '')
            if data:
                linked_list.add(data)

        elif action == 'pop':
            linked_list.pop()

        elif action == 'peek':
            peek_result = linked_list.peek()

        elif action == 'clear':
            linked_list.clear()

    result = linked_list.display()

    return render_template(
        'linkedlist.html',
        result=result,
        peek_result=peek_result
    )

@app.route('/works/queue', methods=['GET', 'POST'])
def queue_page():
    result = None

    if request.method == 'POST':
        action = request.form.get('action')

        if action == 'enqueue':
            data = request.form.get('data', '')
            if data:
                queue.enqueue(data)

        elif action == 'dequeue':
            queue.dequeue()

        elif action == 'peek':
            result = queue.peek()

        elif action == 'clear':
            queue.clear()

    items = queue.display()

    return render_template('queue.html', result=items, peek_result=result)



@app.route('/works/search', methods=['GET', 'POST'])
def search_page():
    numbers = []
    target = None
    result = None
    algorithm = None

    if request.method == 'POST':
        numbers_input = request.form.get('numbers_input', '')
        target_input = request.form.get('target', '')
        algorithm = request.form.get('action')

        try:
            numbers = [
                int(x.strip())
                for x in numbers_input.split(',')
                if x.strip() != ''
            ]

            target = int(target_input)

            if algorithm == 'linear':
                result = linear_search(numbers, target)

            elif algorithm == 'binary':
                numbers = sorted(numbers)
                result = binary_search(numbers, target)

            if result == []:
                result = "Target not found"

        except ValueError:
            result = "Invalid input"

    return render_template(
        'searching.html',
        numbers=numbers,
        target=target,
        result=result,
        algorithm=algorithm
    )



@app.route('/works/binarytree', methods=['GET', 'POST'])
def binarytree_page():
    result = None

    if request.method == 'POST':
        action = request.form.get('action')

        if action == 'insert_parent':
            data = request.form.get('parent', '')

            try:
                inserted = binary_tree.insert_parent(int(data))

                if not inserted:
                    result = "Root already exists. Clear the tree first."

            except ValueError:
                result = "Invalid input"

        elif action == 'insert_child':
            parent = request.form.get('parent', '')
            child = request.form.get('child', '')
            position = request.form.get('position', '')

            try:
                inserted = binary_tree.insert_child(
                    int(parent),
                    int(child),
                    position
                )

                if not inserted:
                    result = "Parent not found or position already occupied"

            except ValueError:
                result = "Invalid input"

        elif action == 'inorder':
            result = binary_tree.inorder()

        elif action == 'preorder':
            result = binary_tree.preorder()

        elif action == 'postorder':
            result = binary_tree.postorder()

        elif action == 'clear':
            binary_tree.clear()

    return render_template(
        'binarytree.html',
        root=binary_tree.root,
        tree=binary_tree.inorder(),
        result=result
    )



@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/send-email', methods=['POST'])
def send_email():
    name = request.form.get('name')
    sender_email = request.form.get('email')
    subject = request.form.get('subject')
    message = request.form.get('message')

    email = EmailMessage()

    email['From'] = os.environ.get('EMAIL_ADDRESS')
    email['To'] = 'alyssaadem013@gmail.com'
    email['Subject'] = subject
    email['Reply-To'] = sender_email

    email.set_content(
        f"Name: {name}\n"
        f"Email: {sender_email}\n\n"
        f"Message:\n{message}"
    )

    try:
        email_address = os.environ.get('EMAIL_ADDRESS')
        email_password = os.environ.get('EMAIL_PASSWORD')

        print("EMAIL ADDRESS:", email_address)
        print("PASSWORD FOUND:", bool(email_password))

        with smtplib.SMTP_SSL('smtp.gmail.com', 465, timeout=30) as smtp:
            smtp.login(email_address, email_password)
            smtp.send_message(email)

        return render_template(
            'contact.html',
            message='Your email was sent successfully!'
        )

    except Exception as e:
        return render_template(
            'contact.html',
            message=f'Error: {e}'
        )


if __name__ == "__main__":
    app.run(debug=True)

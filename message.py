message_list = ["hey", "how are you doing?", "good","nice","ready to program?", "yep"]
sent_messages = []
def show_message(messages):
    for message in messages:
        print(message)

def send_messages(messages):
    for message in messages:
        sent_messages.append(message)
    print(sent_messages)

show_message(message_list)

print(message_list)
send_messages(message_list)
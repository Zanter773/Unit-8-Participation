def send_messages(unsent_messages, sent_messages):
    while unsent_messages:
        current_message = unsent_messages.pop(0)
        print(f'Current Message: \n{current_message}\n')
        sent_messages.append(current_message)
    print(sent_messages)
    

def show_message(messages):
    for message in messages:
        print(message)

message_list = ["hey", "how are you doing?", "good","nice","ready to program?", "yep"]
sent_messages = []

send_messages(message_list, sent_messages)

show_message(message_list)
show_message(sent_messages)




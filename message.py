def send_messages(unsent_messages, sent_messages):
    while unsent_messages:
        current_message = unsent_messages.pop(0)
        print(f'Current Message: \n{current_message}\n')
        sent_messages.append(current_message)
    

def show_message(messages):
    if not messages:
        print('No messages left')
        return
    for message in messages:
        print(message)

message_list = ["hey", "how are you doing?", "good","nice","ready to program?", "yep"]
copied_list = list(message_list)

# 8-10 Completion
sent_messages = []

send_messages(message_list, sent_messages)

show_message(message_list)
show_message(sent_messages)

# 8-11 Completion
sent_messages = []

send_messages(copied_list[:], sent_messages)

show_message(copied_list)
show_message(sent_messages)




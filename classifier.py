course = {'Operating_Systems': ["Semaphore", "Kernel", "Deadlock", "Mutex", "Paging", "Segmentation", "Virtual memory","Context switch" ]
          , 'Computer_Networks' : ["TCP", "UDP", "Router", "Subnet", "Packet","Ip address", "DHCP"]}


def keyword_matching(doc_text):
    for key, value in course.items():
        print(key,":")
        for word in value:
            if word.lower() in doc_text.lower():
                print("matched:", word)
            

sentence = "The kernel manages virtual memory through paging." \
"A semaphore is used to synchronize processes."

print(keyword_matching(sentence))
course = {'Operating_Systems': ["Semaphore", "Kernel", "Deadlock", "Mutex", "Paging", "Segmentation", "Virtual memory","Context switch" ]
          , 'Computer_Networks' : ["TCP", "UDP", "Router", "Subnet", "Packet","Ip address", "DHCP"]}



def keyword_matching(doc_text):
    doc_text = doc_text.lower()
    course_times = {}

    for key, value in course.items():
        match = False
        print("\n",key +":")
        for word in value:
            if word.lower() in doc_text:
                print("matched:", word)
                match = True
                course_times[key] = course_times.get(key,0) + 1
        
        if match == False:
            course_times[key] = course_times.get(key,0) * 0
            print("No matches")

        print("Score:",course_times.get(key,0))

    print(course_times)
    return course_times
                
            


def classify_document(doc_text):
    score = keyword_matching(doc_text)
    score_values = list(score.values())

    

    if not score or max(score_values) == 0:
        detected = "Nothing."
    
    
    elif score_values.count(max(score_values)) > 1: 
        detected = "Ambigous"

    else:
        detected = max(score, key = score.get)

    print("detected: ", detected)
    
    return detected


sentence = "The kernel manages virtual memory through paging." \
" A semaphore is used to syncronization processes. TCP, UDP, Router, Subnet, Packet,Ip address, DHCP "

classify_document(sentence)
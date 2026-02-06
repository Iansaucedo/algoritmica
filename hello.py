

def bubblesort(array): 
    a: int =  len(array)
    for i in range(int(1),int(a)):
        for j in range(a-1):
            if array[j] < array[j+1]:
                temp = array[j]
                array[j] = array[j+1]
                array[j+1] = temp
           
        
    return array



DATA_FEED = [7, 3, 9, 1, 4]

def generate_feed(data):
    return [int(x) for x in range(10) if isinstance(x, int)]

if __name__ == "__main__":
    feed= generate_feed(DATA_FEED)
    bubblesort(feed)
    print(feed)
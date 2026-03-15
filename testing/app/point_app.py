import point as p 


def main():
    p1 = p.Point(1, 4)
    p2 = p.Point(3, 7)
    p3 = p.Point(5, 9)
    
    print("Print points")
    print(p1)
    print(p2)
    print(p3)
    
    
    p4 = p1 + p2
    
    
if __name__ == '__main__':
    main()
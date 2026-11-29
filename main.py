from utils import calculate_sum,format_greeting
def main():
    print("===python===")
    name="Student"
    print(format_greeting(name))
    num1=10
    num2=20
    result=calculate_sum(num1,num2)
    print("{}+{}={}".format(num1,num2,result))
if __name__=="__main__":
    main()

print("second")

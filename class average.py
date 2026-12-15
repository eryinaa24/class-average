N=int(input())
marks=list(map(int, input().split()))

average=sum(marks)/len(marks)
highest=max(marks)
lowest=min(marks)

print(f"Average: {average:.2f}")
print(f"Highest: {highest}")
print(f"Lowest: {lowest}")

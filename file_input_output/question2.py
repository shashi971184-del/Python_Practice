# WAF THAT REPLACE ALL OCCURENCES OF "JAVA" WITH "PYTHON" IN ABOVE FILE.
with open("practice.txt","w") as f:
    data = f.read()

new_data = data.replace("java", "python")
print(new_data)

with open("practice.txt","w") as f:
    f.write(new_data)
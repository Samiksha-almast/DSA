# Merging two dataframes 
student=pd.DataFrame({
    "Rno":[101,102,103],
    "Name" : ["Ashish","Charu","Dev"]
})
marks = pd.DataFrame({
    "Rno":[101,102,103],
    "Python":[78,65,85],
    "DSA":[87,84,85],
    "ADBMS":[85,86,87],
    "NT":[74,65,89]
})
result=pd.merge(
    student,
    marks,
    on="Rno"
)
print(result)
from pyscript import display, document 
def general_weighted_average(e):
science = float(document.getElementById('science').value)
math = float(document.getElementById('math').value)
Eng = float(document.getElementById('english').value)
Fili = float(document.getElementById('filipino').value)
socsci = float(document.getElementById('SS').value)
PE = float(document.getElementById('pe').value)

weighted_sum = (
    science * 5 +
    math * 5 +
    Eng * 5 +
    Fili * 3 +
    Socsci * 3 +
    PE* 1
)

total_units = (5 * 3) + 3 + 3 + 1
gwa = weighted_sum / total_units

display(f'Name: {first_name} {last_name}', target='student_info')
subjects = ['Science', 'Math', 'English', 'Filipino', 'Social Studies', 'PE']

summary = f"""
{subjects[0]}: {science:.0f}
{subjects[1]}: {math:.0f}
{subjects[2]}: {english:.0f}
{subjects[3]}: {filipino:.0f}
{subjects[4]}: {socsci:.0f}
{subjects[5]}: {pe:.0f}
"""
display(summary, target='summary')
display(f'Your general weighted average is {gwa:.2f}', target='output')





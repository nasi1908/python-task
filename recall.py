#Problem Statement: The Project Estimation System
class Developer:
    def CalculateCompletionDays(self,totalwork):
        return totalwork / 1.0

class SeniorDeveloper(Developer):
    def CalculateCompletionDays(self,totalwork):
        return totalwork / 2.5

class JuniorIntern(Developer):
    def CalculateCompletionDays(self,totalwork):
        return totalwork / 0.5
D1=Developer()
D2=SeniorDeveloper()
D3=JuniorIntern()
print("Developer completes the work in",D1.CalculateCompletionDays(50),"days")
print("Senior developer completes the work in ",D2.CalculateCompletionDays(50),"days")
print("Junior Intern completes the work in",D3.CalculateCompletionDays(50),"days")

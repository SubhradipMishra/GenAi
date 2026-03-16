class Batch:

    def __init__(self):
        self._batchName = ""
        self._batchId = ""
        self.noOfStudents = ""

    def setDetails(self, batchName, batchId, noOfStudents):
        self._batchName = batchName ## protected
        self._batchId = batchId ## protected
        self.noOfStudents = noOfStudents

    def getDetails(self):
        print(f"Batch Name:- {self._batchName}")


class Section(Batch):

    def setSectionDetails(self, sectionName, students):
        self.__sectionName = sectionName ## private
        self.__NoOfStudents = students #private

    def getSectionDetails(self):
        print(f"No of students in {self.__sectionName} of batch {self._batchName} is {self.__NoOfStudents}")


B1 = Batch()
B1.setDetails("CSE", 132, 600)
B1.getDetails()

S1 = Section()
S1.setDetails("CSE", 132, 600)   # inherited method
S1.setSectionDetails("E", 86)
S1.getSectionDetails()
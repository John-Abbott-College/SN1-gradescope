from test_helper.jactestcase import JACTestCase
import student_file

class Tests(JACTestCase):
    def test_quality(self):
        self.assertCodeQuality(student_file, "student_file.py")

    def test_returns(self):
        self.assertFunctionReturns(student_file.get_parity, "student_file.py")

    def test_params(self):
        self.assertFunctionParameters(student_file.func_with_params, ["a", "b", "c"])

    def test_num_calls(self):
        self.assertFunctionCalls(student_file.caller1, "called", 1)
        self.assertFunctionCalls(student_file.caller2, "called", 2)
        self.assertFunctionCalls(student_file.caller2, "caller1", 0)

    def test_for(self):

        self.assertFunctionUsesForLoop(student_file.callerN)
        self.assertFunctionUsesForLoop(student_file.caller1)
        
        
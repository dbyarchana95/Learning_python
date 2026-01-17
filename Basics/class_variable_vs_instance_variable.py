class RateOfInterest:
    interest = 0.06
    def __init__(self, name, loan):
        self.name = name
        self.loan = loan
        #self.interest = interest
    def calc_interest(self):
        print("Total interest: ", self.loan*self.interest)

p1 = RateOfInterest("Manish",500000)
p1.interest = 0.08
p1.calc_interest()

p2 = RateOfInterest("Kanika",600000)
p2.interest = 0.09
p2.calc_interest()

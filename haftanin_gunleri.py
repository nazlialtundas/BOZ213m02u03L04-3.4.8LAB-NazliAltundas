#m02u03l04
class WeekDayError(Exception):
    pass


class Weeker:
    days = ['Pzt', 'Sal', 'Çrş', 'Prş', 'Cum', 'Cts', 'Paz']

    def __init__(self, day):
        if day not in self.days:
            raise WeekDayError
        self.__day = day

    def __str__(self):
        return self.__day

    def add_days(self, n):
        index = self.days.index(self.__day)
        index = (index + n) % 7
        self.__day = self.days[index]

    def subtract_days(self, n):
        index = self.days.index(self.__day)
        index = (index - n) % 7
        self.__day = self.days[index]


try:
    weekday = Weeker('Pzt')
    print(weekday)
    weekday.add_days(15)
    print(weekday)
    weekday.subtract_days(23)
    print(weekday)
    weekday = Weeker('Pazartesi')
except WeekDayError:
    print("Üzgünüm sana bu şekilde hizmet edemem.")

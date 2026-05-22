class FourDigitYearConverter:
 regex = "[0-9]{4}"
 def to_python(self, value):
    return int(value)
 def to_url(self, value):
    return "%04d" % value

class VolleySeasonConverter:
 regex = "[0-9]{4}-[0-9]{4}"
 def to_python(self, value):
    return value
 def to_url(self, value):
     return str(value)
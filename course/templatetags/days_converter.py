from django import template

register = template.Library()

@register.filter()
def days_to_months(days):
    if days % 30 == 0:
        return days/30
    else:
        return (days/30, days%30)
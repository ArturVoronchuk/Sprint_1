types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
} 

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
} 

def delete_duplicate(tickets):
    unique_values = []

    for key in list(tickets.keys()):
        new_list = []
        for value in tickets[key]:
            if value not in unique_values:
                unique_values.append(value)
                new_list.append(value)
        tickets[key] = new_list

def criticality_level_of_tickets(types, tickets):
    tickets_by_type = {}
    for key in types:
        types_values = types[key]
        tickets_by_type[types_values] = tickets.get(key,[])
    return tickets_by_type
   
delete_duplicate(tickets)
print(criticality_level_of_tickets(types, tickets))
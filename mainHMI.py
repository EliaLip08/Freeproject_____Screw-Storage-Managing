from nicegui import ui

ui.label('Schraubenlager HMI')
ui.button('Test', on_click=lambda: ui.notify('Es hat Funktioniert'))

ui.run(title='Schraubenlager HMI', native=True)
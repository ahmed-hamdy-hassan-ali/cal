from flet import *



def main(page:Page):
    page.title="calculator"
    page.theme_mode="dark"
    def m(v):
        field.value+=f"{v}"
        page.update()
    def eq(e):
        prop=field.value.replace("x","*").replace("÷","/")
        try:
            sol=str(eval(prop))
            field.value=sol
        except:
            field.value="E"
        
        page.update()
    def clr(e):
        field.value=""
        page.update()
    def rem(e):
        field.value=field.value[:-1]
        page.update()
    field=Text("",)
    place=Row(controls=[
        Column(controls=[
               Button("1",
                bgcolor=Colors.ORANGE,
                on_click=lambda e:m("1")),
               Button("4",
                bgcolor=Colors.ORANGE,
                on_click=lambda e:m("4")),
               Button("7",
                bgcolor=Colors.ORANGE,
                on_click=lambda e:m("7")),
               
                
                Button("+",bgcolor=Colors.BLACK,
                      on_click=lambda e:m("+"))]),
        Column(controls=[
               Button("2",
                bgcolor=Colors.ORANGE
                ,on_click=lambda e:m("2")),
               Button("5",
                bgcolor=Colors.ORANGE,
                on_click=lambda e:m("5")),
               Button("8",
                bgcolor=Colors.ORANGE,
                on_click=lambda e:m("8")),
                Button("-",bgcolor=Colors.BLACK,
                       on_click=lambda e:m("-"))]),
        Column(controls=[
               Button("3",
                bgcolor=Colors.ORANGE,
                on_click=lambda e:m("3")),
               Button("6",
                bgcolor=Colors.ORANGE,
                on_click=lambda e:m("6")),
               Button("9",
                bgcolor=Colors.ORANGE,
                on_click=lambda e:m("9")),
                Button("x",
                       bgcolor=Colors.BLACK,
                       on_click=lambda e:m("x"))]),
Column(controls=[
    Button(
        "=",
        height=80,
        bgcolor=Colors.BLACK,
        on_click=eq
    ),
    Button(
        "C",
        bgcolor=Colors.BLACK,
        on_long_press=clr,
        on_click=rem
    ),
    Button(
                    "0",
                bgcolor=Colors.ORANGE,
                on_click=lambda e:m("0")
                ),
    Button(
        "÷",
        bgcolor=Colors.BLACK,
        on_click=lambda e: m("÷")
    )
])])
    page.add(field,place)
    page.update()

run(main)
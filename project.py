from graphics import *

# 빗살무늬 토기 그리기
def draw_realistic_pottery(win, center_x, center_y):
    shapes = []
    
    pottery = Polygon(
        Point(center_x - 90, center_y - 100), Point(center_x + 90, center_y - 100),
        Point(center_x + 75, center_y - 30),  Point(center_x + 45, center_y + 50),
        Point(center_x, center_y + 120),      Point(center_x - 45, center_y + 50),
        Point(center_x - 75, center_y - 30)
    )
    pottery.setFill("sienna")
    pottery.setOutline("black")
    pottery.setWidth(2)
    pottery.draw(win)
    shapes.append(pottery)

    y_offsets = [-80, -60, -40]
    for y in y_offsets:
        width_offset = 85 if y == -80 else (80 if y == -60 else 75)
        line = Line(Point(center_x - width_offset, center_y + y), 
                    Point(center_x + width_offset, center_y + y))
        line.draw(win)
        shapes.append(line)

    z_y_top = center_y - 25
    z_y_bot = center_y + 15
    for x in [-60, -30, 0, 30]:
        l1 = Line(Point(center_x + x, z_y_top), Point(center_x + x + 15, z_y_bot))
        l2 = Line(Point(center_x + x + 15, z_y_bot), Point(center_x + x + 30, z_y_top))
        l1.draw(win)
        l2.draw(win)
        shapes.extend([l1, l2])

    z_y_top2 = center_y + 30
    z_y_bot2 = center_y + 70
    for x in [-40, -10, 20]:
        l1 = Line(Point(center_x + x, z_y_top2), Point(center_x + x + 15, z_y_bot2))
        l2 = Line(Point(center_x + x + 15, z_y_bot2), Point(center_x + x + 30, z_y_top2))
        l1.draw(win)
        l2.draw(win)
        shapes.extend([l1, l2])

    l1 = Line(Point(center_x - 15, center_y + 80), Point(center_x, center_y + 110))
    l2 = Line(Point(center_x, center_y + 110), Point(center_x + 15, center_y + 80))
    l1.draw(win)
    l2.draw(win)
    shapes.extend([l1, l2])

    return shapes

# 상평통보 그리기
def draw_sangpyeong_tongbo(win, center_x, center_y):
    shapes = []
    
    outer_circle = Circle(Point(center_x, center_y), 90)
    outer_circle.setFill("peru") 
    outer_circle.setOutline("saddlebrown")
    outer_circle.setWidth(3)
    outer_circle.draw(win)
    shapes.append(outer_circle)
    
    rim = Circle(Point(center_x, center_y), 80)
    rim.setOutline("saddlebrown")
    rim.setWidth(2)
    rim.draw(win)
    shapes.append(rim)
    
    hole_size = 25
    inner_square = Rectangle(Point(center_x - hole_size, center_y - hole_size),
                             Point(center_x + hole_size, center_y + hole_size))
    inner_square.setFill("ivory") 
    inner_square.setOutline("saddlebrown")
    inner_square.setWidth(3)
    inner_square.draw(win)
    shapes.append(inner_square)
    
    t_top = create_ui_text(win, center_x, center_y - 55, "常", 24, "saddlebrown")
    t_bot = create_ui_text(win, center_x, center_y + 55, "平", 24, "saddlebrown")
    t_right = create_ui_text(win, center_x + 55, center_y, "通", 24, "saddlebrown")
    t_left = create_ui_text(win, center_x - 55, center_y, "寶", 24, "saddlebrown")
    shapes.extend([t_top, t_bot, t_right, t_left])
    
    return shapes

# 매화 문양 그리기
def draw_auspicious_flower(win, center_x, center_y):
    shapes = []
    
    bg_circle = Circle(Point(center_x, center_y), 90)
    bg_circle.setFill("white")
    bg_circle.setOutline("lightgray")
    bg_circle.setWidth(2)
    bg_circle.draw(win)
    shapes.append(bg_circle)

    inner_rim = Circle(Point(center_x, center_y), 75)
    inner_rim.setOutline("darkseagreen")
    inner_rim.setWidth(3)
    inner_rim.draw(win)
    shapes.append(inner_rim)

    petal_offsets = [(0, -35), (-33, -11), (-21, 28), (21, 28), (33, -11)]
    for dx, dy in petal_offsets:
        petal = Circle(Point(center_x + dx, center_y + dy), 25)
        petal.setFill("lightpink")
        petal.setOutline("crimson")
        petal.setWidth(2)
        petal.draw(win)
        shapes.append(petal)

    center_core = Circle(Point(center_x, center_y), 15)
    center_core.setFill("gold")
    center_core.setOutline("goldenrod")
    center_core.setWidth(2)
    center_core.draw(win)
    shapes.append(center_core)
    
    return shapes

# 이미지 삽입 함수 
def draw_museum_map(win, center_x, center_y, filename):
    drawn_objs = []
    try:
        bg_image = Image(Point(center_x, center_y), filename)
        bg_image.draw(win)
        drawn_objs.append(bg_image)
    except:
        fallback = Rectangle(Point(center_x - 150, center_y - 150), Point(center_x + 150, center_y + 150))
        fallback.setFill("lightgray")
        fallback.draw(win)
        txt = Text(Point(center_x, center_y), f"여기에 '{filename}'\n이미지가 표시됩니다.")
        txt.draw(win)
        drawn_objs.extend([fallback, txt])
    return drawn_objs

# 텍스트 생성 함수
def create_ui_text(win, x, y, msg, size=15, color="black"):
    txt = Text(Point(x, y), msg)
    txt.setSize(size)
    txt.setFill(color)
    txt.setStyle("bold")
    txt.draw(win)
    return txt

def main():
    win = GraphWin("행소박물관 가상 투어", 1400, 750)
    
    divider = Line(Point(800, 0), Point(800, 750))
    divider.setWidth(3)
    divider.draw(win)
    
    current_floor = 1
    map_title = create_ui_text(win, 400, 40, "행소박물관 1층 평면도", 24)
    current_map_objs = draw_museum_map(win, 400, 340, "map1f.png") 
    
    # 층 이동 버튼 UI
    btn_1f = Rectangle(Point(150, 680), Point(350, 730))
    btn_1f.setFill("lightblue")
    btn_1f.draw(win)
    create_ui_text(win, 250, 705, "1층 평면도 보기", 16, "black")
    
    btn_2f = Rectangle(Point(450, 680), Point(650, 730))
    btn_2f.setFill("lightgreen")
    btn_2f.draw(win)
    create_ui_text(win, 550, 705, "2층 평면도 보기", 16, "black")

    # UI 배경
    create_ui_text(win, 1100, 40, "전시실 상세 정보", 24)
    info_box = Rectangle(Point(840, 80), Point(1360, 680))
    info_box.setFill("ivory")
    info_box.draw(win)
    
    # 종료 버튼
    exit_btn = Rectangle(Point(1250, 700), Point(1360, 740))
    exit_btn.setFill("mistyrose")
    exit_btn.setOutline("red")
    exit_btn.draw(win)
    create_ui_text(win, 1305, 720, "종료하기", 15, "red")

    info_text = create_ui_text(win, 1100, 160, "현재 1층입니다.\n원하는 전시실 구역을 클릭하세요.", 18, "blue")
    desc_text = create_ui_text(win, 1100, 600, "", 16)
    
    current_drawn_objects = [] 

    while True:
        click_pt = win.getMouse()
        cx = click_pt.getX()
        cy = click_pt.getY()
        
        # 종료 버튼
        if (1250 <= cx <= 1360) and (700 <= cy <= 740):
            break
            
        # 1층 버튼 클릭
        elif (150 <= cx <= 350) and (680 <= cy <= 730):
            if current_floor != 1:
                current_floor = 1
                map_title.setText("행소박물관 1층 평면도")
                for obj in current_map_objs:
                    obj.undraw()
                current_map_objs = draw_museum_map(win, 400, 340, "map1f.png")
                
                for obj in current_drawn_objects:
                    obj.undraw()
                current_drawn_objects.clear()
                info_text.setText("현재 1층입니다.\n원하는 전시실 구역을 클릭하세요.")
                info_text.setFill("blue")
                desc_text.setText("")
                
        # 2층 버튼 클릭
        elif (450 <= cx <= 650) and (680 <= cy <= 730):
            if current_floor != 2:
                current_floor = 2
                map_title.setText("행소박물관 2층 평면도")
                for obj in current_map_objs:
                    obj.undraw()
                current_map_objs = draw_museum_map(win, 400, 340, "map2f.png")
                
                for obj in current_drawn_objects:
                    obj.undraw()
                current_drawn_objects.clear()
                info_text.setText("현재 2층입니다.\n원하는 전시실 구역을 클릭하세요.")
                info_text.setFill("blue")
                desc_text.setText("")

        # ---------- 층별 개별 상호작용 ----------
        
        # 현재 1층일 때만 동작
        elif current_floor == 1:
            rect1_hit = (234 <= cx <= 465) and (212 <= cy <= 292)
            rect2_hit = (234 <= cx <= 366) and (291 <= cy <= 324)
            
            if rect1_hit or rect2_hit:  
                for obj in current_drawn_objects:
                    obj.undraw()
                current_drawn_objects.clear()
                
                info_text.setText("특별전시실 (동곡실)\n\n[특별전: 식물과 상징 - 식물 길상문의 세계]")
                info_text.setFill("black")                
                desc_text.setText("과거 선조들이 가구, 도자기 등에\n새겼던 전통 문양입니다.\n\n매화는 추위를 이겨내고\n피어나는 생명력을 상징합니다.")
                
                drawn = draw_auspicious_flower(win, 1100, 390)
                current_drawn_objects.extend(drawn)

        # 현재 2층일 때만 동작
        elif current_floor == 2:
            room1_rect1 = (444 <= cx <= 545) and (277 <= cy <= 489)
            room1_rect2 = (432 <= cx <= 446) and (408 <= cy <= 451)

            room2_rect1 = (252 <= cx <= 353) and (279 <= cy <= 489)
            room2_rect2 = (353 <= cx <= 366) and (408 <= cy <= 450)

            if room1_rect1 or room1_rect2:
                for obj in current_drawn_objects:
                    obj.undraw()
                current_drawn_objects.clear()
                
                info_text.setText("제1전시실 (선사와 원사 문화 전시실)\n\n[대표 유물: 빗살무늬 토기]")
                info_text.setFill("black")                
                desc_text.setText("신석기 시대를 대표하는\n뾰족한 밑의 토기입니다.\n\n모래에 꽂아 세우기 위해\n이렇게 만들어졌습니다.")
                
                drawn = draw_realistic_pottery(win, 1100, 390)
                current_drawn_objects.extend(drawn)

            elif room2_rect1 or room2_rect2:
                for obj in current_drawn_objects:
                    obj.undraw()
                current_drawn_objects.clear()
                
                info_text.setText("제2전시실 (가야실과 도자실)\n\n[대표 유물: 상평통보]")
                info_text.setFill("black")
                desc_text.setText("조선 후기에 널리 쓰인\n대표적인 금속 화폐입니다.\n\n둥근 모양은 하늘,\n네모난 구멍은 땅을 의미합니다.")
                
                drawn = draw_sangpyeong_tongbo(win, 1100, 390)
                current_drawn_objects.extend(drawn)

    win.close()

if __name__ == "__main__":
    main()

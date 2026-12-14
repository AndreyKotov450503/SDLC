"""Статические диаграммы ЛР6. Запуск: python3 build_diagrams.py (требуется pycairo)."""
from pathlib import Path

from umlkit import Diagram

ROOT = Path(__file__).resolve().parent.parent


def save(d, png, title):
    d.save(ROOT / "img" / f"{png}.png", ROOT / "pdf" / f"{title}.pdf")


def classes():
    d = Diagram(2900, 1900)
    d.klass(80, 80, 760, "JournalPage", ["– draft : WorkoutDraft"], ["+ onSaveClick()"])
    d.klass(80, 480, 760, "WorkoutController",
            ["– recordWorkout : RecordWorkoutUseCase"],
            ["+ create(userId : UUID,", "     draft : WorkoutDraft) : Result"])
    d.klass(1060, 420, 820, "RecordWorkoutUseCase",
            ["– workouts : WorkoutRepository", "– goals : GoalRepository", "– analytics : Analytics"],
            ["+ execute(userId : UUID,", "     draft : WorkoutDraft) : Result",
             "– validate(draft) : ValidationError [0..1]"])
    d.klass(2080, 80, 740, "Analytics", [],
            ["+ series(workouts, metric, from, to)", "     : Point [*]",
             "+ recalculate(workouts, goals)", "     : Recalculation",
             "– evaluate(goal, workouts) : GoalStatus"])
    d.klass(2080, 600, 740, "Recalculation",
            ["– series : Point [*]", "– goalStatuses : GoalStatus [*]"])
    d.klass(80, 920, 840, "JpaRepository<T, ID>", [],
            ["+ save(entity : T) : T", "+ delete(entity : T)"], "interface")
    d.klass(80, 1380, 840, "WorkoutRepository", [],
            ["+ findByIdAndUserId(id, userId)", "     : Workout [0..1]",
             "+ findByUserIdAndExerciseId(userId,", "     exerciseId) : Workout [*]"], "interface")
    d.klass(1130, 1180, 680, "Workout",
            ["– id : UUID", "– userId : UUID", "– date : LocalDate", "– exerciseId : UUID"])
    d.klass(2080, 1160, 740, "SetResult",
            ["– ordinal : Int", "– repetitions : Int [0..1]", "– weightKg : Double [0..1]",
             "– durationSeconds : Long [0..1]", "– distanceMeters : Double [0..1]"])

    d.depend([(460, 80 + 78 + 64 + 64), (460, 480)]); d.text(480, 390, "«REST»")
    d.assoc([(840, 590), (1060, 590)])
    d.assoc([(1880, 520), (1980, 520), (1980, 240), (2080, 240)])
    uc_bottom = 420 + 78 + 3 * 42 + 22 + 3 * 42 + 22
    d.assoc([(1180, uc_bottom), (1180, 1080), (1000, 1080), (1000, 1500), (920, 1500)])
    d.depend([(2450, 80 + 78 + 28 + 5 * 42 + 22), (2450, 600)]); d.text(2470, 520, "«create»")
    d.general([(500, 1380), (500, 920 + 108 + 28 + 2 * 42 + 22)])
    d.depend([(920, 1620), (1470, 1620), (1470, 1180 + 78 + 4 * 42 + 22 + 28)])
    d.text(1200, 1600, "«use»", anchor="c")
    d.depend([(1470, uc_bottom), (1470, 1180)]); d.text(1490, 1010, "«create»")
    d.compose([(1810, 1330), (2080, 1330)])
    d.text(1870, 1305, "1"); d.text(2060, 1305, "1..*", anchor="r")
    save(d, "class-workout", "Диаграмма классов")


def components():
    d = Diagram(2940, 1960)
    d.rect(80, 80, 2360, 1800)
    d.path([(80, 180), (2440, 180)])
    d.text(1260, 145, "«subsystem» Workout Progress & Planning", 44, True, "c")
    d.comp_icon(2370, 105)
    d.text(1260, 235, "internal structure", 36, anchor="c")

    d.component(180, 290, 520, 1500, "Web UI")
    rows = [("Accounts", "AccountService"), ("Catalog", "CatalogService"), ("Journal", "JournalService"),
            ("Planner", "PlanService"), ("Goals", "GoalService"), ("Data Transfer", "TransferService")]
    bus = 1700
    for i, (name, iface) in enumerate(rows):
        y = 290 + i * 264
        d.component(1080, y, 540, 180, name)
        mid = y + 90
        d.path([(700, mid), (1080, mid)]); d.lollipop(890, mid, "l"); d.port(700, mid); d.port(1080, mid)
        d.text(890, mid - 40, iface, 34, anchor="c")
        sql_y = y + 140
        d.path([(1620, sql_y), (bus, sql_y)]); d.port(1620, sql_y)
    d.path([(bus, 430), (bus, 290 + 5 * 264 + 140)])

    # AnalyticsService: Journal и Goals
    d.component(1900, 770, 460, 190, "Analytics")
    ay = 290 + 2 * 264 + 50
    gy = 290 + 4 * 264 + 50
    d.path([(1620, ay), (1900, ay)]); d.port(1620, ay); d.port(1900, ay)
    d.path([(1620, gy), (1790, gy), (1790, ay)]); d.port(1620, gy)
    d.lollipop(1820, ay, "l")
    d.text(1855, ay - 140, "AnalyticsService", 34, anchor="c")

    # SQL через порт границы подсистемы
    d.component(2560, 1360, 320, 220, "PostgreSQL")
    d.path([(bus, 1470), (2560, 1470)]); d.lollipop(2500, 1470, "l"); d.port(2440, 1470); d.port(2560, 1470)
    d.text(2500, 1420, "SQL", 34, anchor="c")
    save(d, "component-workout", "Диаграмма компонентов")


def deployment():
    d = Diagram(2800, 1800)
    d.node3d(80, 130, 2020, 1600)
    d.text(1090, 195, "«device»", 36, anchor="c")
    d.text(1090, 250, "Workout Server (Docker Compose)", 44, True, "c")

    d.rect(140, 310, 1360, 1370)
    d.text(820, 365, "«executionEnvironment»", 36, anchor="c")
    d.text(820, 420, "Application Container / JVM", 42, True, "c")
    d.rect(185, 470, 1270, 590)
    d.text(820, 525, "«artifact» workout.jar", 40, True, "c")
    d.path([(185, 560), (1455, 560)])
    d.rect(235, 600, 450, 65)
    d.text(460, 644, "«folder» com/kolmir/workout", 32, True, "c")
    d.rect(235, 665, 1170, 355)
    for x, name in ((280, "RecordWorkoutUseCase.class"), (840, "Analytics.class")):
        d.rect(x, 720, 520, 190)
        d.text(x + 260, 790, "«file»", 36, anchor="c")
        d.text(x + 260, 860, name, 36, True, "c")
    d.component(210, 1390, 480, 200, "Journal")
    d.component(960, 1390, 480, 200, "Analytics")
    for x, tx in ((540, 450), (1100, 1200)):
        d.depend([(x, 910), (tx, 1390)])
    d.text(545, 1200, "«manifest»", 34)
    d.text(1180, 1200, "«manifest»", 34)
    d.path([(690, 1490), (960, 1490)]); d.lollipop(825, 1490, "l"); d.port(690, 1490); d.port(960, 1490)
    d.text(825, 1360, "AnalyticsService", 34, anchor="c")

    d.rect(1660, 620, 390, 470)
    d.text(1855, 675, "«executionEnvironment»", 30, anchor="c")
    d.text(1855, 725, "DB Container", 38, True, "c")
    d.text(1855, 775, "PostgreSQL", 34, anchor="c")
    d.rect(1700, 840, 310, 180)
    d.text(1855, 910, "«artifact»", 34, anchor="c")
    d.text(1855, 975, "DB Schema", 36, True, "c")
    d.path([(1500, 860), (1660, 860)])
    d.text(1580, 840, "SQL / TCP", 30, anchor="c")
    d.cylinder(1660, 1240, 390, 210)
    d.text(1855, 1360, "Database Volume", 36, True, "c")
    d.text(1855, 1405, "(pgdata)", 32, anchor="c")
    d.path([(1855, 1090), (1855, 1240)])

    d.node3d(2330, 340, 390, 470)
    d.text(2525, 420, "«device»", 36, anchor="c")
    d.text(2525, 485, "Client Device", 40, True, "c")
    d.text(2525, 580, "Web Browser", 40, True, "c")
    d.text(2525, 630, "(React SPA)", 32, anchor="c")
    d.path([(2130, 575), (2330, 575)])
    d.text(2230, 555, "HTTPS", 34, anchor="c")
    save(d, "deployment-workout", "Диаграмма развёртывания")


if __name__ == "__main__":
    classes()
    components()
    deployment()

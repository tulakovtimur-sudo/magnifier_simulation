import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button


FOCAL_LENGTH_DEFAULT = 10.0
OBJECT_DIST_DEFAULT = 6.0
TARGET_MAG_DEFAULT = 2.5
OBJECT_HEIGHT = 2.5
EPSILON = 0.05


AXIS_X_LIMIT = 40.0
AXIS_Y_LIMIT = 15.0
LENS_HEIGHT = 11.0
MIN_FOCAL = -20.0
MAX_FOCAL = 20.0




def calculate_optics(d_o, f):
    if abs(f) < EPSILON:
        return -d_o, 1.0, "Плоское стекло (преломления нет)"


    if f > 0 and abs(d_o - f) < EPSILON:
        return None, None, "В фокусе (изображения нет)"


    d_i = 1.0 / ((1.0 / f) - (1.0 / d_o))
    magnification = -d_i / d_o


    if f < 0:
        img_type = "Мнимое, прямое, уменьшенное (Рассеивающая)"
    elif d_o < f:
        img_type = "Мнимое, прямое (Режим лупы)"
    else:
        img_type = "Действительное, перевёрнутое"


    return d_i, magnification, img_type




def solve_focal_for_magnifier(d_o, target_m):
    if target_m <= 1.0 + EPSILON:
        return None
    return (target_m * d_o) / (target_m - 1.0)




def draw_lens(ax, f):
    ax.plot([0, 0], [-LENS_HEIGHT, LENS_HEIGHT], color='dodgerblue', linewidth=2.5)
    if f > EPSILON:
        ax.plot(0, LENS_HEIGHT, marker='^', color='dodgerblue', markersize=9)
        ax.plot(0, -LENS_HEIGHT, marker='v', color='dodgerblue', markersize=9)
    elif f < -EPSILON:
        ax.plot(0, LENS_HEIGHT, marker='v', color='dodgerblue', markersize=9)
        ax.plot(0, -LENS_HEIGHT, marker='^', color='dodgerblue', markersize=9)




fig, ax = plt.subplots(figsize=(11, 7.0))
plt.subplots_adjust(left=0.08, right=0.95, top=0.89, bottom=0.30)




def draw_scene(d_o, f, note=""):
    ax.clear()


    ax.axhline(0, color='black', linewidth=1.2)
    draw_lens(ax, f)


    if abs(f) >= EPSILON:
        ax.scatter([-f, f, -2 * f, 2 * f], [0, 0, 0, 0], color='crimson', zorder=5)
        left_label = 'F' if f > 0 else 'F\''
        right_label = 'F\'' if f > 0 else 'F'
        ax.text(-abs(f), -1.2, left_label, ha='center', color='crimson', fontweight='bold')
        ax.text(abs(f), -1.2, right_label, ha='center', color='crimson', fontweight='bold')
        ax.text(-2 * abs(f), -1.2, f'2{left_label}', ha='center', color='crimson')
        ax.text(2 * abs(f), -1.2, f'2{right_label}', ha='center', color='crimson')


    obj_x = -d_o
    ax.annotate(
        '', xy=(obj_x, OBJECT_HEIGHT), xytext=(obj_x, 0),
        arrowprops=dict(arrowstyle='->', color='forestgreen', lw=2.5)
    )
    ax.text(obj_x, OBJECT_HEIGHT + 0.5, 'Предмет', color='forestgreen', ha='center', fontweight='bold')


    d_i, magnification, img_type = calculate_optics(d_o, f)


    if abs(f) < EPSILON:
        ax.plot([obj_x, AXIS_X_LIMIT], [OBJECT_HEIGHT, OBJECT_HEIGHT], color='goldenrod', lw=1.5)
        ax.plot([obj_x, AXIS_X_LIMIT], [0, 0], color='mediumorchid', lw=1.5)
        info_text = (
            f"Фокусное расстояние (f): {f:.2f} см\n"
            f"Расстояние до предмета (d_o): {d_o:.2f} см\n"
            f"Расстояние до изображения (d_i): {d_i:.2f} см\n"
            f"Линейное увеличение (M): {magnification:.2f}x\n"
            f"Статус: {img_type}"
        )
    elif d_i is None:
        ax.plot([obj_x, 0], [OBJECT_HEIGHT, OBJECT_HEIGHT], color='goldenrod', lw=1.5)
        slope_f = -OBJECT_HEIGHT / f
        ax.plot([0, AXIS_X_LIMIT], [OBJECT_HEIGHT, OBJECT_HEIGHT + slope_f * AXIS_X_LIMIT], color='goldenrod', lw=1.5)


        slope_center = OBJECT_HEIGHT / obj_x
        ax.plot([obj_x, AXIS_X_LIMIT], [OBJECT_HEIGHT, slope_center * AXIS_X_LIMIT], color='mediumorchid', lw=1.5)


        info_text = (
            f"Фокусное расстояние (f): {f:.2f} см\n"
            f"Расстояние до предмета (d_o): {d_o:.2f} см\n"
            f"Расстояние до изображения (d_i): ∞\n"
            f"Линейное увеличение (M): ∞\n"
            f"Статус: {img_type}"
        )
    else:
        img_x = d_i
        img_h = OBJECT_HEIGHT * magnification


        ax.annotate(
            '', xy=(img_x, img_h), xytext=(img_x, 0),
            arrowprops=dict(arrowstyle='->', color='darkorange', lw=2.5, ls='--' if d_i < 0 else '-')
        )
        ax.text(
            img_x, img_h + (0.6 if img_h >= 0 else -1.3),
            'Изображение', color='darkorange', ha='center', fontweight='bold'
        )


        ax.plot([obj_x, 0], [OBJECT_HEIGHT, OBJECT_HEIGHT], color='goldenrod', lw=1.5)
        slope_1 = -OBJECT_HEIGHT / f
        ax.plot([0, AXIS_X_LIMIT], [OBJECT_HEIGHT, OBJECT_HEIGHT + slope_1 * AXIS_X_LIMIT], color='goldenrod', lw=1.5)
        if d_i < 0:
            ax.plot([img_x, 0], [img_h, OBJECT_HEIGHT], color='goldenrod', lw=1.2, ls=':')


        slope_2 = OBJECT_HEIGHT / obj_x
        ax.plot([obj_x, AXIS_X_LIMIT], [OBJECT_HEIGHT, slope_2 * AXIS_X_LIMIT], color='mediumorchid', lw=1.5)
        if d_i < 0:
            ax.plot([img_x, obj_x], [img_h, OBJECT_HEIGHT], color='mediumorchid', lw=1.2, ls=':')


        ax.plot([obj_x, 0], [OBJECT_HEIGHT, img_h], color='teal', lw=1.5)
        ax.plot([0, AXIS_X_LIMIT], [img_h, img_h], color='teal', lw=1.5)
        if d_i < 0:
            ax.plot([img_x, 0], [img_h, img_h], color='teal', lw=1.2, ls=':')


        info_text = (
            f"Фокусное расстояние (f): {f:.2f} см\n"
            f"Расстояние до предмета (d_o): {d_o:.2f} см\n"
            f"Расстояние до изображения (d_i): {d_i:.2f} см\n"
            f"Линейное увеличение (M): {magnification:.2f}x\n"
            f"Статус: {img_type}"
        )


    if note:
        info_text += f"\n{note}"


    ax.text(
        0.02, 0.96, info_text, transform=ax.transAxes,
        fontsize=10, verticalalignment='top',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='whitesmoke', edgecolor='gray', alpha=0.9)
    )


    lens_kind = 'собирающей' if f > 0 else 'рассеивающей'
    if abs(f) < EPSILON:
        lens_kind = 'плоской'


    ax.set_xlim(-AXIS_X_LIMIT, AXIS_X_LIMIT)
    ax.set_ylim(-AXIS_Y_LIMIT, AXIS_Y_LIMIT)
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.set_xlabel('Координата X (см)')
    ax.set_ylabel('Высота Y (см)')
    ax.set_title(f'Моделирование тонкой {lens_kind} линзы', fontsize=13, fontweight='bold')
    fig.canvas.draw_idle()




ax_do = plt.axes([0.22, 0.18, 0.62, 0.03])
ax_f = plt.axes([0.22, 0.12, 0.62, 0.03])
ax_m = plt.axes([0.22, 0.06, 0.45, 0.03])


slider_do = Slider(ax_do, 'Расстояние d_o (см)', 1.0, 35.0, valinit=OBJECT_DIST_DEFAULT, valstep=0.1)
slider_f = Slider(ax_f, 'Фокус f (см)', MIN_FOCAL, MAX_FOCAL, valinit=FOCAL_LENGTH_DEFAULT, valstep=0.1)
slider_m = Slider(ax_m, 'Цель M (лупа)', 1.2, 5.0, valinit=TARGET_MAG_DEFAULT, valstep=0.1)


ax_fit = plt.axes([0.70, 0.055, 0.14, 0.04])
btn_fit = Button(ax_fit, 'Подобрать f', hovercolor='0.9')


ax_reset = plt.axes([0.85, 0.055, 0.10, 0.04])
btn_reset = Button(ax_reset, 'Сброс', hovercolor='0.9')




def update(val):
    draw_scene(slider_do.val, slider_f.val)




def fit_focal(event):
    f_needed = solve_focal_for_magnifier(slider_do.val, slider_m.val)
    if f_needed is None:
        return
    slider_f.eventson = False
    if f_needed > MAX_FOCAL:
        slider_f.set_val(MAX_FOCAL)
        slider_f.eventson = True
        draw_scene(
            slider_do.val,
            MAX_FOCAL,
            f"Подбор: нужно f = {f_needed:.2f} см (ограничено {MAX_FOCAL:.0f} см)"
        )
        return
    slider_f.set_val(round(f_needed, 1))
    slider_f.eventson = True
    draw_scene(slider_do.val, slider_f.val, f"Подбор под M = +{slider_m.val:.1f}x: f = {f_needed:.2f} см")




def reset(event):
    slider_do.reset()
    slider_f.reset()
    slider_m.reset()




slider_do.on_changed(update)
slider_f.on_changed(update)
btn_fit.on_clicked(fit_focal)
btn_reset.on_clicked(reset)


draw_scene(OBJECT_DIST_DEFAULT, FOCAL_LENGTH_DEFAULT)
plt.show()
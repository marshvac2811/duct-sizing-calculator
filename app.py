"""
app.py — Ductwork Sizing Calculator
Run locally: python app.py  →  http://127.0.0.1:5010
"""
from flask import Flask, render_template, request
import calculator as calc

app = Flask(__name__)

SIZING_DEFAULTS = {
    "flow_m3hr": "", "material": "gss", "method": "velocity",
    "target_velocity_ms": "", "target_friction": "",
}
FITTINGS_DEFAULTS = {
    "diameter_mm": "", "straight_length_m": "", "friction_pa_per_m": "",
}
RECT_DEFAULTS = {"width_mm": "", "height_mm": "", "flow_m3hr": ""}


@app.route("/", methods=["GET", "POST"])
def sizing():
    result, error = None, None
    form_values = dict(SIZING_DEFAULTS)
    if request.method == "POST":
        for key in form_values:
            form_values[key] = request.form.get(key, "")
        try:
            material = calc.DUCT_MATERIALS[form_values["material"]]
            roughness = material["roughness_mm"]
            flow = float(form_values["flow_m3hr"])

            if form_values["method"] == "velocity":
                result = calc.size_duct_velocity_method(
                    flow, float(form_values["target_velocity_ms"]), roughness
                )
            else:
                result = calc.size_duct_equal_friction_method(
                    flow, float(form_values["target_friction"]), roughness
                )
        except ValueError as e:
            error = str(e)
        except Exception:
            error = "Please enter valid numeric values."

    return render_template(
        "sizing.html", materials=calc.DUCT_MATERIALS, form_values=form_values,
        result=result, error=error, active="sizing"
    )


@app.route("/fittings", methods=["GET", "POST"])
def fittings():
    result, error = None, None
    form_values = dict(FITTINGS_DEFAULTS)
    fitting_counts_form = {}
    if request.method == "POST":
        for key in form_values:
            form_values[key] = request.form.get(key, "")
        for key in calc.FITTING_LD_RATIOS:
            fitting_counts_form[key] = request.form.get(f"fitting_{key}", "0")
        try:
            fitting_counts = {k: int(v or 0) for k, v in fitting_counts_form.items()}
            result = calc.calculate_fittings_loss(
                diameter_mm=float(form_values["diameter_mm"]),
                straight_length_m=float(form_values["straight_length_m"]),
                friction_pa_per_m=float(form_values["friction_pa_per_m"]),
                fitting_counts=fitting_counts,
            )
        except ValueError as e:
            error = str(e)
        except Exception:
            error = "Please enter valid numeric values."

    return render_template(
        "fittings.html", fitting_types=calc.FITTING_LD_RATIOS, form_values=form_values,
        fitting_counts_form=fitting_counts_form, result=result, error=error, active="fittings"
    )


@app.route("/rectangular", methods=["GET", "POST"])
def rectangular():
    result, error = None, None
    form_values = dict(RECT_DEFAULTS)
    if request.method == "POST":
        for key in form_values:
            form_values[key] = request.form.get(key, "")
        try:
            result = calc.calculate_rectangular_equivalent(
                width_mm=float(form_values["width_mm"]),
                height_mm=float(form_values["height_mm"]),
                flow_m3hr=float(form_values["flow_m3hr"]),
            )
        except ValueError as e:
            error = str(e)
        except Exception:
            error = "Please enter valid numeric values."

    return render_template("rectangular.html", form_values=form_values, result=result, error=error, active="rectangular")


if __name__ == "__main__":
    app.run(debug=True, port=5010)

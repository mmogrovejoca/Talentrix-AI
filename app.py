import os
from flask import Flask, request, render_template_string

app = Flask(__name__)

INDEX_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>AI Talent Evaluator</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 2rem auto; max-width: 800px; background-color: #f4f7f6; color: #333; }
        h1 { color: #2c3e50; text-align: center; }
        .form-container { background: #fff; padding: 2rem; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
        label { font-weight: bold; margin-bottom: 0.5rem; display: block; }
        textarea { width: 100%; height: 150px; margin-bottom: 1.5rem; padding: 0.5rem; border: 1px solid #ccc; border-radius: 4px; box-sizing: border-box; }
        button { background-color: #3498db; color: #fff; padding: 0.75rem 1.5rem; font-size: 1rem; border: none; border-radius: 4px; cursor: pointer; width: 100%; }
        button:hover { background-color: #2980b9; }
    </style>
</head>
<body>
    <h1>Evaluador de Talento AI</h1>
    <div class="form-container">
        <form action="/evaluate" method="POST">
            <label for="job_description">Descripción del Puesto (Job Description):</label>
            <textarea id="job_description" name="job_description" required placeholder="Ingresa los requisitos del puesto..."></textarea>

            <label for="cv">CV del Candidato:</label>
            <textarea id="cv" name="cv" required placeholder="Ingresa el currículum del candidato..."></textarea>

            <button type="submit">Evaluar Candidato</button>
        </form>
    </div>
</body>
</html>
"""

RESULT_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Resultados de Evaluación AI</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 2rem auto; max-width: 800px; background-color: #f4f7f6; color: #333; }
        h1, h2, h3 { color: #2c3e50; }
        .result-container { background: #fff; padding: 2rem; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
        .score-box { background-color: #e8f8f5; border: 2px solid #1abc9c; padding: 1rem; text-align: center; border-radius: 8px; margin-bottom: 2rem; }
        .score-box h2 { margin: 0; color: #16a085; font-size: 2.5rem; }
        .score-box p { margin: 0; font-weight: bold; color: #7f8c8d; }
        .section { margin-bottom: 1.5rem; }
        .back-link { display: inline-block; margin-top: 2rem; color: #3498db; text-decoration: none; font-weight: bold; }
        .back-link:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <h1>Informe Ejecutivo de Evaluación</h1>
    <div class="result-container">
        <div class="score-box">
            <h2>{{ score }}%</h2>
            <p>Compatibilidad Global</p>
        </div>

        <div class="section">
            <h3>Resumen del Candidato</h3>
            <p>{{ summary }}</p>
        </div>

        <div class="section">
            <h3>Fortalezas Principales</h3>
            <ul>
                {% for f in strengths %}
                <li>{{ f }}</li>
                {% endfor %}
            </ul>
        </div>

        <div class="section">
            <h3>Brechas Identificadas y Riesgos</h3>
            <ul>
                {% for w in weaknesses %}
                <li>{{ w }}</li>
                {% endfor %}
            </ul>
        </div>

        <div class="section">
            <h3>Preguntas Sugeridas para Entrevista</h3>
            <ul>
                {% for q in questions %}
                <li>{{ q }}</li>
                {% endfor %}
            </ul>
        </div>

        <div class="section">
            <h3>Recomendación Final</h3>
            <p><strong>{{ recommendation }}</strong></p>
        </div>

        <a href="/" class="back-link">&larr; Evaluar otro candidato</a>
    </div>
</body>
</html>
"""

@app.route('/', methods=['GET'])
def index():
    return render_template_string(INDEX_TEMPLATE)

@app.route('/evaluate', methods=['POST'])
def evaluate():
    job_description = request.form.get('job_description', '')
    cv = request.form.get('cv', '')

    # Aquí iría la llamada real a la API del LLM (ej. OpenAI) inyectando SYSTEM_PROMPT.md,
    # parseando la respuesta JSON devuelta y poblando estas variables.
    # Como no tenemos API key de LLM en este entorno, se provee un mock robusto con la estructura requerida.

    # TODO: Implementar integración LLM:
    # prompt = open("SYSTEM_PROMPT.md").read()
    # response = openai.ChatCompletion.create(
    #     model="gpt-4",
    #     messages=[{"role": "system", "content": prompt},
    #               {"role": "user", "content": f"JD: {job_description}\nCV: {cv}"}]
    # )
    # data = parse_response(response)

    mock_data = {
        "score": 85,
        "summary": "El candidato presenta una sólida experiencia técnica que se alinea fuertemente con la descripción del puesto. Muestra progresión de carrera y un buen nivel de profesionalismo.",
        "strengths": [
            "Amplia experiencia en tecnologías requeridas.",
            "Evidencia de liderazgo en proyectos anteriores.",
            "Excelente capacidad de comunicación según redacción del CV."
        ],
        "weaknesses": [
            "No menciona explícitamente experiencia con herramientas de Cloud Computing solicitadas.",
            "Vacío laboral de 6 meses en 2021."
        ],
        "questions": [
            "Técnica (Avanzada): ¿Cómo diseñarías una arquitectura escalable para este proyecto considerando las limitaciones de memoria?",
            "Conductual (STAR): Cuéntame de una vez donde tuviste que liderar un equipo en un proyecto con tiempos de entrega muy ajustados. ¿Cuál fue la situación y qué resultado obtuviste?",
            "Brecha: Veo que no mencionas experiencia en Cloud. ¿Qué plataforma conoces mejor y cómo te adaptarías a nuestro stack?"
        ],
        "recommendation": "CONTRATAR - Perfil altamente recomendado con necesidad de capacitación inicial en Cloud."
    }

    return render_template_string(RESULT_TEMPLATE, **mock_data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

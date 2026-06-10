def process_evaluation(job_description, cv):
    """
    Mock implementation of the LLM evaluation logic.
    En una aplicación real, aquí se integraría con la API de OpenAI u otro modelo.
    """
    return {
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

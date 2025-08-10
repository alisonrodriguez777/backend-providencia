import pandas as pd
import random
import spacy
import re
from spacy.lang.es.stop_words import STOP_WORDS
import os
datos= [
    ("No quiero salir de la cama, todo me parece inútil.", "depresion"),
    ("Últimamente he perdido el interés en todo lo que solía disfrutar.", "depresion"),
    ("Me siento vacío y cansado todo el tiempo, incluso después de dormir.", "depresion"),
    ("No tengo energía ni para comer o hablar con mi familia.", "depresion"),
    ("He pensado en desaparecer, pero no tengo el valor de hacer nada.", "depresion"),
    ("Desde que murió mi madre, no puedo levantar cabeza.", "depresion"),
    ("Me cuesta mucho concentrarme, y nada me emociona.", "depresion"),
    ("Siento una tristeza constante, sin razón aparente.", "depresion"),
    ("Nada tiene sentido, ni el trabajo ni mis relaciones.", "depresion"),
    ("Duermo mucho pero nunca descanso, sigo agotado.", "depresion"),
    ("Ya no me importa si como o no, he perdido el apetito completamente.", "depresion"),
    ("Lloro sin razón y me siento desesperanzado sobre el futuro.", "depresion"),
    ("No puedo disfrutar de las cosas que antes me hacían feliz como jugar.", "depresion"),
    ("Me siento como si estuviera en un hoyo profundo del que no puedo salir.", "depresion"),
    ("Prefiero estar solo porque siento que soy una carga para todos.", "depresion"),
    ("Todo me parece gris y sin color, como si nada tuviera vida.", "depresion"),
    ("No tengo ganas de hacer nada, ni siquiera ver televisión.", "depresion"),
    ("Siento un peso enorme en el pecho que no me deja respirar bien.", "depresion"),
    ("He dejado de cuidar mi higiene personal porque no me importa.", "depresion"),
    ("Pienso que sería mejor si no hubiera nacido.", "depresion"),
    ("Me levanto cansado aunque haya dormido muchas horas.", "depresion"),
    ("Ya no hablo con mis amigos porque no tengo energía.", "depresion"),
    ("Siento que estoy viviendo en cámara lenta, todo me cuesta mucho.", "depresion"),
    ("No puedo concentrarme en mis tareas escolares, se me olvida todo.", "depresion"),
    ("Tengo pesadillas constantes y me despierto asustado.", "depresion"),

    # === BAJA AUTOESTIMA - Casos individuales ===
    ("Siento que no sirvo para nada, siempre fracaso.", "baja_autoestima"),
    ("No me considero una persona valiosa.", "baja_autoestima"),
    ("Creo que todos me ven como una molestia.", "baja_autoestima"),
    ("No merezco que nadie me quiera o me respete.", "baja_autoestima"),
    ("Siempre cometo errores, soy torpe e inútil.", "baja_autoestima"),
    ("Me cuesta aceptar cumplidos, no creo que sean sinceros.", "baja_autoestima"),
    ("Evito hablar con otros porque pienso que soy inferior.", "baja_autoestima"),
    ("No tengo confianza en mis habilidades.", "baja_autoestima"),
    ("Siento que no encajo en ningún lugar.", "baja_autoestima"),
    ("Pienso que mi opinión nunca es importante.", "baja_autoestima"),

    # Más casos de baja autoestima
    ("Siempre me comparo con otros y salgo perdiendo.", "baja_autoestima"),
    ("Creo que soy feo y que nadie querría ser mi amigo.", "baja_autoestima"),
    ("Cuando algo sale mal, siempre es mi culpa.", "baja_autoestima"),
    ("No me atrevo a participar en clase porque seguro digo algo tonto.", "baja_autoestima"),
    ("Pienso que mis padres estarían mejor sin mí.", "baja_autoestima"),
    ("Evito los espejos porque no me gusta lo que veo.", "baja_autoestima"),
    ("Creo que todo lo que hago está mal.", "baja_autoestima"),
    ("No merezco tener cosas buenas en mi vida.", "baja_autoestima"),
    ("Siento que soy una decepción para mi familia.", "baja_autoestima"),
    ("Prefiero quedarme callado porque mis ideas no valen nada.", "baja_autoestima"),
    ("No soy lo suficientemente inteligente como los demás.", "baja_autoestima"),
    ("Siempre elijo quedarme atrás porque no soy bueno en nada.", "baja_autoestima"),
    ("Creo que la gente habla mal de mí cuando no estoy.", "baja_autoestima"),
    ("No me atrevo a intentar cosas nuevas porque seguro fallo.", "baja_autoestima"),
    ("Siento que ocupo demasiado espacio y molesto a todos.", "baja_autoestima"),

    # === MALA CONDUCTA - Casos individuales ===
    ("Golpeé la pared porque estaba furioso.", "mala_conducta"),
    ("Grité a mi madre y luego rompí cosas en mi cuarto.", "mala_conducta"),
    ("Empujé a un compañero porque se burló de mí.", "mala_conducta"),
    ("Me sacaron del colegio por pelearme otra vez.", "mala_conducta"),
    ("No puedo controlar mi ira, y a veces lanzo cosas.", "mala_conducta"),
    ("Dañé los útiles escolares de otro niño por venganza.", "mala_conducta"),
    ("No sigo las reglas porque me molestan los adultos.", "mala_conducta"),
    ("Reacciono con violencia cuando me critican.", "mala_conducta"),
    ("Me insultaron y respondí golpeando la mesa.", "mala_conducta"),
    ("He sido suspendido por conducta agresiva varias veces.", "mala_conducta"),

    # Más casos de mala conducta
    ("Rayé las paredes del baño del colegio con malas palabras.", "mala_conducta"),
    ("Escondí las cosas de mi hermana porque me molestó.", "mala_conducta"),
    ("Mentí a mis padres sobre haber hecho la tarea.", "mala_conducta"),
    ("Robé dinero del monedero de mi mamá para comprar dulces.", "mala_conducta"),
    ("Amenacé a un niño más pequeño porque quería su almuerzo.", "mala_conducta"),
    ("Falté a clases sin permiso para ir a jugar videojuegos.", "mala_conducta"),
    ("Rompí el teléfono de mi papá porque me regañó.", "mala_conducta"),
    ("Empujé a mi abuela cuando me dijo que no podía salir.", "mala_conducta"),
    ("Tiré mi mochila al suelo y pisé mis cuadernos.", "mala_conducta"),
    ("Insulté a la maestra cuando me llamó la atención.", "mala_conducta"),
    ("Escupí a un compañero que no me prestó su juguete.", "mala_conducta"),
    ("Rompi la ventana de mi cuarto con una pelota a propósito.", "mala_conducta"),
    ("No hice caso cuando me dijeron que me calmara.", "mala_conducta"),
    ("Tiré comida al suelo porque no me gustó.", "mala_conducta"),
    ("Arranqué las páginas de mi libro de texto por rabia.", "mala_conducta"),

    # === COMBINACIONES DE DOS CONDICIONES ===

    # DEPRESIÓN + BAJA AUTOESTIMA
    ("Me siento muy triste y creo que no valgo nada, todo es mi culpa.", "depresion,baja_autoestima"),
    ("No tengo energía para nada y además pienso que soy un fracaso.", "depresion,baja_autoestima"),
    ("Estoy siempre cansado y creo que soy una carga para mi familia.", "depresion,baja_autoestima"),
    ("Ya no disfruto nada y siento que no sirvo para nada.", "depresion,baja_autoestima"),
    ("Lloro mucho y pienso que nadie me querría si me conociera realmente.", "depresion,baja_autoestima"),
    ("Me siento vacío por dentro y creo que soy inferior a todos.", "depresion,baja_autoestima"),
    ("No tengo ganas de levantarme porque soy inútil de todas formas.", "depresion,baja_autoestima"),
    ("Todo me parece sin sentido y encima soy torpe para todo.", "depresion,baja_autoestima"),
    ("Duermo mucho pero sueño que soy un fracaso y todos me odian.", "depresion,baja_autoestima"),
    ("Perdí interés en todo y además no soy bueno en nada.", "depresion,baja_autoestima"),

    # DEPRESIÓN + MALA CONDUCTA
    ("Estoy muy triste y por eso golpeo cosas cuando me molesto.", "depresion,mala_conducta"),
    ("No tengo energía pero cuando algo me frustra exploto en rabia.", "depresion,mala_conducta"),
    ("Me siento desesperanzado y por eso no me importa romper reglas.", "depresion,mala_conducta"),
    ("Lloro mucho y después grito a todo el mundo.", "depresion,mala_conducta"),
    ("Ya nada me importa así que hago lo que se me ocurre sin pensar.", "depresion,mala_conducta"),
    ("Me siento vacío y lleno de ira al mismo tiempo.", "depresion,mala_conducta"),
    ("No duermo bien y por eso estoy irritable y agresivo todo el día.", "depresion,mala_conducta"),
    ("Perdí el interés en todo y ahora solo siento rabia.", "depresion,mala_conducta"),
    ("Estoy triste y cansado pero exploto por cualquier cosa.", "depresion,mala_conducta"),
    ("No tengo esperanza y por eso destruyo mis cosas.", "depresion,mala_conducta"),

    # BAJA AUTOESTIMA + MALA CONDUCTA
    ("Creo que soy inútil y por eso me desquito golpeando.", "baja_autoestima,mala_conducta"),
    ("No me considero valioso y cuando alguien me critica me pongo agresivo.", "baja_autoestima,mala_conducta"),
    ("Pienso que todos me ven mal así que prefiero atacar primero.", "baja_autoestima,mala_conducta"),
    ("Me siento inferior y por eso necesito demostrar que soy fuerte.", "baja_autoestima,mala_conducta"),
    ("Creo que no sirvo para nada y eso me da mucha rabia.", "baja_autoestima,mala_conducta"),
    ("No confío en mí mismo y por eso reacciono mal cuando me señalan errores.", "baja_autoestima,mala_conducta"),
    ("Siento que no encajo y por eso me comporto mal para llamar la atención.", "baja_autoestima,mala_conducta"),
    ("Creo que soy un fracaso y eso me hace enojar con todo el mundo.", "baja_autoestima,mala_conducta"),
    ("No me acepto como soy y por eso busco pelea con otros.", "baja_autoestima,mala_conducta"),
    ("Pienso que mi opinión no vale y por eso prefiero usar la fuerza.", "baja_autoestima,mala_conducta"),

    # === COMBINACIONES DE TRES CONDICIONES ===
    ("Me siento muy triste, creo que no valgo nada y por eso rompo cosas cuando me enojo.",
     "depresion,baja_autoestima,mala_conducta"),
    ("No tengo energía, me considero inútil y además me peleo con todos.", "depresion,baja_autoestima,mala_conducta"),
    ("Lloro mucho, pienso que soy un fracaso y exploto en rabia sin control.",
     "depresion,baja_autoestima,mala_conducta"),
    ("Ya nada me importa, no me quiero nada y por eso me porto mal.", "depresion,baja_autoestima,mala_conducta"),
    ("Estoy siempre cansado, creo que molesto a todos y reacciono con violencia.",
     "depresion,baja_autoestima,mala_conducta"),
    ("Me siento vacío, pienso que no sirvo y por eso busco pelea.", "depresion,baja_autoestima,mala_conducta"),
    ("Perdí interés en todo, me veo como basura y destruyo lo que encuentro.",
     "depresion,baja_autoestima,mala_conducta"),
    ("No duermo bien, me odio a mí mismo y golpeo cuando me frustro.", "depresion,baja_autoestima,mala_conducta"),
    ("Todo me parece sin sentido, creo que soy inferior y me desquito con otros.",
     "depresion,baja_autoestima,mala_conducta"),
    ("Tengo pesadillas, pienso que no merezco amor y por eso me comporto agresivamente.",
     "depresion,baja_autoestima,mala_conducta"),


    # === MÁS VARIACIONES ESPECÍFICAS ===

    # Depresión con diferentes intensidades y contextos
    ("Desde que cambié de escuela no he podido adaptarme, me siento perdido.", "depresion"),
    ("Los fines de semana me quedo en cama viendo el techo durante horas.", "depresion"),
    ("No logro sentir alegría ni cuando pasan cosas buenas.", "depresion"),
    ("He bajado mucho de peso porque no tengo hambre nunca.", "depresion"),
    ("Siento como si tuviera una nube negra siguiéndome a todas partes.", "depresion"),
    ("Ya no me río con los chistes que antes me parecían graciosos.", "depresion"),
    ("Tengo ganas de llorar todo el tiempo sin saber por qué.", "depresion"),
    ("Me cuesta trabajo levantarme para ir al baño.", "depresion"),
    ("Siento que vivo en un mundo diferente al de los demás.", "depresion"),
    ("No puedo imaginar un futuro donde sea feliz.", "depresion"),

    # Baja autoestima con matices diferentes
    ("Cuando alguien me felicita pienso que es por lástima.", "baja_autoestima"),
    ("Evito participar en actividades porque creo que voy a quedar mal.", "baja_autoestima"),
    ("Pienso que mis padres me querían más cuando era más pequeño.", "baja_autoestima"),
    ("No me atrevo a expresar mis gustos porque pueden burlarse.", "baja_autoestima"),
    ("Creo que si la gente me conociera realmente no les gustaría.", "baja_autoestima"),
    ("Siempre pido disculpas aunque no haya hecho nada malo.", "baja_autoestima"),
    ("Pienso que mis logros son solo suerte, no mérito mío.", "baja_autoestima"),
    ("Me da pánico hablar en público porque todos van a notar que soy tonto.", "baja_autoestima"),
    ("Creo que mis hermanos son mejores que yo en todo.", "baja_autoestima"),
    ("No me defiendo cuando me molestan porque creo que me lo merezco.", "baja_autoestima"),

    # Mala conducta con diferentes contextos
    ("Rayé el carro del vecino porque su música me molesta.", "mala_conducta"),
    ("Le grité groserías a mi abuela cuando me regañó.", "mala_conducta"),
    ("Tiré mi almuerzo a la basura para que mi mamá se preocupara.", "mala_conducta"),
    ("Hice trampa en el examen y cuando me cacharon negué todo.", "mala_conducta"),
    ("Empujé a mi primo pequeño porque quería el control del videojuego.", "mala_conducta"),
    ("Rompí el juguete favorito de mi hermana por venganza.", "mala_conducta"),
    ("No hice la tarea a propósito para molestar a la maestra.", "mala_conducta"),
    ("Aventé piedras a los perros del parque.", "mala_conducta"),
    ("Escribí malas palabras en el pizarrón cuando no había nadie.", "mala_conducta"),
    ("Le quité el dinero del recreo a un niño más pequeño.", "mala_conducta"),

    ("No quiero salir de la cama, todo me parece inútil.", "depresion"),
    ("Últimamente he perdido el interés en todo lo que solía disfrutar.", "depresion"),
    ("Me siento vacío y cansado todo el tiempo, incluso después de dormir.", "depresion"),
    ("No tengo energía ni para comer o hablar con mi familia.", "depresion"),
    ("He pensado en desaparecer, pero no tengo el valor de hacer nada.", "depresion"),
    ("Desde que murió mi madre, no puedo levantar cabeza.", "depresion"),
    ("Me cuesta mucho concentrarme, y nada me emociona.", "depresion"),
    ("Siento una tristeza constante, sin razón aparente.", "depresion"),
    ("Nada tiene sentido, ni el trabajo ni mis relaciones.", "depresion"),
    ("Duermo mucho pero nunca descanso, sigo agotado.", "depresion"),
    ("Siento que no sirvo para nada, siempre fracaso.", "baja_autoestima"),
    ("No me considero una persona valiosa.", "baja_autoestima"),
    ("Creo que todos me ven como una molestia.", "baja_autoestima"),
    ("No merezco que nadie me quiera o me respete.", "baja_autoestima"),
    ("Siempre cometo errores, soy torpe e inútil.", "baja_autoestima"),
    ("Me cuesta aceptar cumplidos, no creo que sean sinceros.", "baja_autoestima"),
    ("Evito hablar con otros porque pienso que soy inferior.", "baja_autoestima"),
    ("No tengo confianza en mis habilidades.", "baja_autoestima"),
    ("Siento que no encajo en ningún lugar.", "baja_autoestima"),
    ("Pienso que mi opinión nunca es importante.", "baja_autoestima"),
    ("Golpeé la pared porque estaba furioso.", "mala_conducta"),
    ("Grité a mi madre y luego rompé cosas en mi cuarto.", "mala_conducta"),
    ("Empujé a un compañero porque se burló de mí.", "mala_conducta"),
    ("Me sacaron del colegio por pelearme otra vez.", "mala_conducta"),
    ("No puedo controlar mi ira, y a veces lanzo cosas.", "mala_conducta"),
    ("Dañé los útiles escolares de otro niño por venganza.", "mala_conducta"),
    ("No sigo las reglas porque me molestan los adultos.", "mala_conducta"),
    ("Reacciono con violencia cuando me critican.", "mala_conducta"),
    ("Me insultaron y respondí golpeando la mesa.", "mala_conducta"),
    ("He sido suspendido por conducta agresiva varias veces.", "mala_conducta"),

    # === CASOS DE ANSIEDAD SOCIAL / BAJA AUTOESTIMA (CASOS COMPLEJOS) ===
    ("Me da mucho miedo hablar en clase porque todos se van a reír de mí si me equivoco", "baja_autoestima"),
    ("No levanto la mano aunque sepa la respuesta porque pienso que voy a decir algo tonto", "baja_autoestima"),
    ("Me escondo en el recreo porque no quiero que noten que estoy solo", "baja_autoestima"),
    ("Me como las uñas cuando estoy nervioso en el colegio hasta que sangran", "baja_autoestima"),
    ("Prefiero no participar para que no se den cuenta de que no soy inteligente", "baja_autoestima"),
    ("Me da vergüenza todo lo que hago, hasta respirar fuerte me da pena", "baja_autoestima"),
    ("No hablo en clase pero en casa sí porque mi familia no me juzga", "baja_autoestima"),
    ("Me sudan las manos cuando tengo que hablar en público", "baja_autoestima"),
    ("No hago la tarea porque tengo miedo de que esté mal", "baja_autoestima"),
    ("Me quedo callado cuando me preguntan algo aunque sepa la respuesta", "baja_autoestima"),
    ("Evito a mis compañeros porque creo que no les caigo bien", "baja_autoestima"),
    ("No juego con otros porque siempre pierdo y se burlan", "baja_autoestima"),
    ("Me da pánico leer en voz alta porque me trabé una vez", "baja_autoestima"),
    ("Finjo estar enfermo para no ir al colegio cuando hay presentaciones", "baja_autoestima"),
    ("Me siento en el fondo del salón para que no me vean", "baja_autoestima"),
    ("Cuando me elogian pienso que es por lástima", "baja_autoestima"),
    ("No me defiendo cuando me molestan porque creo que me lo merezco", "baja_autoestima"),
    ("Evito los espejos porque no me gusta como me veo", "baja_autoestima"),
    ("Siempre pido disculpas aunque no haya hecho nada malo", "baja_autoestima"),
    ("Me da terror equivocarme delante de otros", "baja_autoestima"),
    ("Prefiero quedarme callado porque mis ideas no valen nada", "baja_autoestima"),
    ("No me atrevo a expresar mis gustos porque pueden burlarse", "baja_autoestima"),
    ("Creo que si la gente me conociera realmente no les gustaría", "baja_autoestima"),
    ("Me tiemblan las manos cuando tengo que escribir en el pizarrón", "baja_autoestima"),
    ("No participo en juegos porque tengo miedo de hacer el ridículo", "baja_autoestima"),

    # === DEPRESIÓN MÁS ESPECÍFICA ===
    ("Ya no me importa si como o no, he perdido el apetito completamente", "depresion"),
    ("Lloro sin razón y me siento desesperanzado sobre el futuro", "depresion"),
    ("No puedo disfrutar de las cosas que antes me hacían feliz como jugar", "depresion"),
    ("Me siento como si estuviera en un hoyo profundo del que no puedo salir", "depresion"),
    ("Prefiero estar solo porque siento que soy una carga para todos", "depresion"),
    ("Todo me parece gris y sin color, como si nada tuviera vida", "depresion"),
    ("No tengo ganas de hacer nada, ni siquiera ver televisión", "depresion"),
    ("Siento un peso enorme en el pecho que no me deja respirar bien", "depresion"),
    ("He dejado de cuidar mi higiene personal porque no me importa", "depresion"),
    ("Pienso que sería mejor si no hubiera nacido", "depresion"),
    ("Me levanto cansado aunque haya dormido muchas horas", "depresion"),
    ("Ya no hablo con mis amigos porque no tengo energía", "depresion"),
    ("Siento que estoy viviendo en cámara lenta, todo me cuesta mucho", "depresion"),
    ("No puedo concentrarme en mis tareas escolares, se me olvida todo", "depresion"),
    ("Tengo pesadillas constantes y me despierto asustado", "depresion"),
    ("Los fines de semana me quedo en cama viendo el techo durante horas", "depresion"),
    ("No logro sentir alegría ni cuando pasan cosas buenas", "depresion"),
    ("He bajado mucho de peso porque no tengo hambre nunca", "depresion"),
    ("Siento como si tuviera una nube negra siguiéndome a todas partes", "depresion"),
    ("Ya no me río con los chistes que antes me parecían graciosos", "depresion"),
    ("Tengo ganas de llorar todo el tiempo sin saber por qué", "depresion"),
    ("Me cuesta trabajo levantarme para ir al baño", "depresion"),
    ("Siento que vivo en un mundo diferente al de los demás", "depresion"),
    ("No puedo imaginar un futuro donde sea feliz", "depresion"),

    # === MALA CONDUCTA MÁS ESPECÍFICA ===
    ("Rayé el carro del vecino porque su música me molesta", "mala_conducta"),
    ("Le grité groserías a mi abuela cuando me regañó", "mala_conducta"),
    ("Tiré mi almuerzo a la basura para que mi mamá se preocupara", "mala_conducta"),
    ("Hice trampa en el examen y cuando me cacharon negué todo", "mala_conducta"),
    ("Empujé a mi primo pequeño porque quería el control del videojuego", "mala_conducta"),
    ("Rompí el juguete favorito de mi hermana por venganza", "mala_conducta"),
    ("No hice la tarea a propósito para molestar a la maestra", "mala_conducta"),
    ("Aventé piedras a los perros del parque", "mala_conducta"),
    ("Escribí malas palabras en el pizarrón cuando no había nadie", "mala_conducta"),
    ("Le quité el dinero del recreo a un niño más pequeño", "mala_conducta"),
    ("Rayé las paredes del baño del colegio con malas palabras", "mala_conducta"),
    ("Escondí las cosas de mi hermana porque me molestó", "mala_conducta"),
    ("Mentí a mis padres sobre haber hecho la tarea", "mala_conducta"),
    ("Robé dinero del monedero de mi mamá para comprar dulces", "mala_conducta"),
    ("Amenacé a un niño más pequeño porque quería su almuerzo", "mala_conducta"),
    ("Falté a clases sin permiso para ir a jugar videojuegos", "mala_conducta"),
    ("Rompí el teléfono de mi papá porque me regañó", "mala_conducta"),
    ("Empujé a mi abuela cuando me dijo que no podía salir", "mala_conducta"),
    ("Tiré mi mochila al suelo y pisé mis cuadernos", "mala_conducta"),
    ("Insulté a la maestra cuando me llamó la atención", "mala_conducta"),
    ("Escupí a un compañero que no me prestó su juguete", "mala_conducta"),
    ("Rompí la ventana de mi cuarto con una pelota a propósito", "mala_conducta"),
    ("No hice caso cuando me dijeron que me calmara", "mala_conducta"),
    ("Tiré comida al suelo porque no me gustó", "mala_conducta"),
    ("Arranqué las páginas de mi libro de texto por rabia", "mala_conducta"),

    # === COMBINACIONES DE DOS CONDICIONES ===
    # DEPRESIÓN + BAJA AUTOESTIMA
    ("Me siento muy triste y creo que no valgo nada, todo es mi culpa", "depresion,baja_autoestima"),
    ("No tengo energía para nada y además pienso que soy un fracaso", "depresion,baja_autoestima"),
    ("Estoy siempre cansado y creo que soy una carga para mi familia", "depresion,baja_autoestima"),
    ("Ya no disfruto nada y siento que no sirvo para nada", "depresion,baja_autoestima"),
    ("Lloro mucho y pienso que nadie me querría si me conociera realmente", "depresion,baja_autoestima"),
    ("Me siento vacío por dentro y creo que soy inferior a todos", "depresion,baja_autoestima"),
    ("No tengo ganas de levantarme porque soy inútil de todas formas", "depresion,baja_autoestima"),
    ("Todo me parece sin sentido y encima soy torpe para todo", "depresion,baja_autoestima"),
    ("Duermo mucho pero sueño que soy un fracaso y todos me odian", "depresion,baja_autoestima"),
    ("Perdí interés en todo y además no soy bueno en nada", "depresion,baja_autoestima"),
    ("Lloro en silencio porque no quiero molestar, creo que no merezco ayuda", "depresion,baja_autoestima"),
    ("Me siento triste todo el tiempo y pienso que soy feo", "depresion,baja_autoestima"),
    ("No tengo fuerzas ni para bañarme y creo que huelo mal", "depresion,baja_autoestima"),
    ("Estoy siempre triste y me da vergüenza que me vean así", "depresion,baja_autoestima"),
    ("No puedo concentrarme y creo que soy tonto", "depresion,baja_autoestima"),

    # DEPRESIÓN + MALA CONDUCTA
    ("Estoy muy triste y por eso golpeo cosas cuando me molesto", "depresion,mala_conducta"),
    ("No tengo energía pero cuando algo me frustra exploto en rabia", "depresion,mala_conducta"),
    ("Me siento desesperanzado y por eso no me importa romper reglas", "depresion,mala_conducta"),
    ("Lloro mucho y después grito a todo el mundo", "depresion,mala_conducta"),
    ("Ya nada me importa así que hago lo que se me ocurre sin pensar", "depresion,mala_conducta"),
    ("Me siento vacío y lleno de ira al mismo tiempo", "depresion,mala_conducta"),
    ("No duermo bien y por eso estoy irritable y agresivo todo el día", "depresion,mala_conducta"),
    ("Perdí el interés en todo y ahora solo siento rabia", "depresion,mala_conducta"),
    ("Estoy triste y cansado pero exploto por cualquier cosa", "depresion,mala_conducta"),
    ("No tengo esperanza y por eso destruyo mis cosas", "depresion,mala_conducta"),
    ("Me siento mal todo el tiempo y rompo cosas para desahogarme", "depresion,mala_conducta"),
    ("Lloro de frustración y luego golpeo la pared", "depresion,mala_conducta"),
    ("Estoy deprimido y enojado con el mundo", "depresion,mala_conducta"),
    ("No me importa nada así que hago travesuras", "depresion,mala_conducta"),
    ("Estoy triste y por eso me porto mal para llamar la atención", "depresion,mala_conducta"),

    # BAJA AUTOESTIMA + MALA CONDUCTA
    ("Creo que soy inútil y por eso me desquito golpeando", "baja_autoestima,mala_conducta"),
    ("No me considero valioso y cuando alguien me critica me pongo agresivo", "baja_autoestima,mala_conducta"),
    ("Pienso que todos me ven mal así que prefiero atacar primero", "baja_autoestima,mala_conducta"),
    ("Me siento inferior y por eso necesito demostrar que soy fuerte", "baja_autoestima,mala_conducta"),
    ("Creo que no sirvo para nada y eso me da mucha rabia", "baja_autoestima,mala_conducta"),
    ("No confío en mí mismo y por eso reacciono mal cuando me señalan errores", "baja_autoestima,mala_conducta"),
    ("Siento que no encajo y por eso me comporto mal para llamar la atención", "baja_autoestima,mala_conducta"),
    ("Creo que soy un fracaso y eso me hace enojar con todo el mundo", "baja_autoestima,mala_conducta"),
    ("No me acepto como soy y por eso busco pelea con otros", "baja_autoestima,mala_conducta"),
    ("Pienso que mi opinión no vale y por eso prefiero usar la fuerza", "baja_autoestima,mala_conducta"),
    ("Me siento tonto y por eso empujo a otros cuando se ríen", "baja_autoestima,mala_conducta"),
    ("Creo que soy feo y por eso dañé el espejo del baño", "baja_autoestima,mala_conducta"),
    ("No me considero importante así que rompo cosas para que me noten", "baja_autoestima,mala_conducta"),
    ("Pienso que no le caigo bien a nadie y por eso los molesto", "baja_autoestima,mala_conducta"),
    ("Me avergüenzo de mí mismo y exploto cuando alguien me mira", "baja_autoestima,mala_conducta"),

    # === COMBINACIONES DE TRES CONDICIONES ===
    ("Me siento muy triste, creo que no valgo nada y por eso rompo cosas cuando me enojo",
     "depresion,baja_autoestima,mala_conducta"),
    ("No tengo energía, me considero inútil y además me peleo con todos", "depresion,baja_autoestima,mala_conducta"),
    ("Lloro mucho, pienso que soy un fracaso y exploto en rabia sin control",
     "depresion,baja_autoestima,mala_conducta"),
    ("Ya nada me importa, no me quiero nada y por eso me porto mal", "depresion,baja_autoestima,mala_conducta"),
    ("Estoy siempre cansado, creo que molesto a todos y reacciono con violencia",
     "depresion,baja_autoestima,mala_conducta"),
    ("Me siento vacío, pienso que no sirvo y por eso busco pelea", "depresion,baja_autoestima,mala_conducta"),
    ("Perdí interés en todo, me veo como basura y destruyo lo que encuentro",
     "depresion,baja_autoestima,mala_conducta"),
    ("No duermo bien, me odio a mí mismo y golpeo cuando me frustro", "depresion,baja_autoestima,mala_conducta"),
    ("Todo me parece sin sentido, creo que soy inferior y me desquito con otros",
     "depresion,baja_autoestima,mala_conducta"),
    ("Tengo pesadillas, pienso que no merezco amor y por eso me comporto agresivamente",
     "depresion,baja_autoestima,mala_conducta"),
    ("Estoy deprimido, me siento inútil y rompo cosas para desahogarme", "depresion,baja_autoestima,mala_conducta"),
    ("Lloro de tristeza y vergüenza, luego golpeo la pared", "depresion,baja_autoestima,mala_conducta"),
    ("Me siento mal conmigo mismo, triste y enojado con todos", "depresion,baja_autoestima,mala_conducta"),
    ("No valgo nada, estoy deprimido y por eso me porto mal", "depresion,baja_autoestima,mala_conducta"),
    ("Odio mi vida, me odio a mí mismo y odio a los demás", "depresion,baja_autoestima,mala_conducta"),



    # === CASOS ESPECÍFICOS PARA MEJORAR LA DETECCIÓN ===
    # Casos que NO son mala conducta pero podrían confundirse
    ("No hablo en clase porque me da vergüenza pero en casa sí hablo", "baja_autoestima"),
    ("Me escondo en el recreo para que no me vean comiendo solo", "baja_autoestima"),
    ("Me como las uñas hasta sangrar cuando estoy nervioso", "baja_autoestima"),
    ("Finjo estar enfermo para no ir al colegio cuando hay exámenes", "baja_autoestima"),
    ("No entrego las tareas porque tengo miedo de que estén mal", "baja_autoestima"),
    ("Me quedo callado cuando me hacen bullying porque creo que me lo merezco", "baja_autoestima"),
    ("Evito jugar con otros porque siempre pierdo y se burlan", "baja_autoestima"),
    ("Me da pánico hablar en público desde que me trabé leyendo", "baja_autoestima"),
    ("Prefiero sentarme solo en el comedor para que no me juzguen", "baja_autoestima"),

    # Casos que SÍ son mala conducta para reforzar la detección
    ("Pateé la puerta cuando me dijeron que no podía salir", "mala_conducta"),
    ("Tiré todos mis juguetes al suelo porque estaba enojado", "mala_conducta"),
    ("Mordí a mi hermano cuando me quitó mi tablet", "mala_conducta"),
    ("Rayé la mesa del comedor con un clavo por coraje", "mala_conducta"),
    ("Aventé mi plato de comida contra la pared", "mala_conducta"),
    ("Rompí mis lentes a propósito para que me compraran otros", "mala_conducta"),
    ("Jalé el cabello de mi prima porque no me prestó su muñeca", "mala_conducta"),
    ("Escupí la medicina porque sabía feo", "mala_conducta"),
    ("Patee a mi perro porque me orinó mis zapatos", "mala_conducta"),
    ("Rompí la regla de mi compañero porque me caía mal", "mala_conducta"),

    # === DEPRESIÓN ===
    ("Lloro casi todos los días y no sé por qué.", "depresion"),
    ("Nada me emociona, ni siquiera las cosas que antes me gustaban.", "depresion"),
    ("Siento como si estuviera atrapado en un pozo sin salida.", "depresion"),
    ("Me duele el cuerpo pero no estoy enfermo, solo triste.", "depresion"),
    ("Últimamente me cuesta respirar del miedo que siento todo el día.", "depresion"),
    ("No tengo fuerzas para salir de la cama por las mañanas.", "depresion"),
    ("A veces pienso que si desaparezco, nadie se daría cuenta.", "depresion"),
    ("No sé cómo explicar lo que siento, pero me duele estar vivo.", "depresion"),
    ("Siento que cargo un peso que no puedo soltar nunca.", "depresion"),
    ("Me da igual si las cosas salen mal, ya no me importa nada.", "depresion"),

    # === BAJA AUTOESTIMA ===
    ("Soy torpe para todo lo que intento hacer.", "baja_autoestima"),
    ("Siempre arruino las cosas, no sirvo para nada.", "baja_autoestima"),
    ("Creo que todos son mejores que yo en todo.", "baja_autoestima"),
    ("Me da vergüenza hablar porque seguro digo algo tonto.", "baja_autoestima"),
    ("No me gusta cómo soy, ojalá fuera diferente.", "baja_autoestima"),
    ("Me comparo con los demás y siempre salgo perdiendo.", "baja_autoestima"),
    ("No me siento capaz de hacer nada bien.", "baja_autoestima"),
    ("Evito participar porque sé que lo haré mal.", "baja_autoestima"),
    ("Siento que no merezco que me traten bien.", "baja_autoestima"),
    ("Cuando me miran, pienso que se burlan de mí.", "baja_autoestima"),



    # === DEPRESIÓN + MALA CONDUCTA ===
    ("Estoy tan molesto conmigo que tiré mis cosas al suelo y grité.", "depresion,mala_conducta"),
    ("No quiero ver a nadie, y por eso empujé a todos en el recreo.", "depresion,mala_conducta"),
    ("Me sentía tan mal que rompí el cuaderno sin razón.", "depresion,mala_conducta"),
    ("Insulté a mi mejor amigo porque no supe cómo pedir ayuda.", "depresion,mala_conducta"),
    ("Rompí el control del televisor porque sentía una rabia que no entiendo.", "depresion,mala_conducta"),
    ("A veces golpeo la pared porque me siento inútil.", "depresion,mala_conducta"),
    ("Estaba tan triste que tiré la comida al piso sin razón.", "depresion,mala_conducta"),
    ("No hablé con nadie y terminé gritando cuando me hablaron.", "depresion,mala_conducta"),
    ("Estuve todo el día apagado y al final lancé mi mochila por rabia.", "depresion,mala_conducta"),
    ("Empujé a un compañero porque no sabía cómo decir que necesitaba estar solo.", "depresion,mala_conducta"),

    # === BAJA AUTOESTIMA + MALA CONDUCTA ===
    ("Me siento tan inútil que rompí mi dibujo en clase.", "baja_autoestima,mala_conducta"),
    ("Grité en clase porque pensé que nadie me tomaría en cuenta si no lo hacía.", "baja_autoestima,mala_conducta"),
    ("No quería participar porque me siento tonto, así que pateé la silla.", "baja_autoestima,mala_conducta"),
    ("Me escondí en el baño y rayé la pared porque odio cómo soy.", "baja_autoestima,mala_conducta"),
    ("Me dijeron que lo hice bien, pero no lo creí y rompí mi trabajo.", "baja_autoestima,mala_conducta"),
    ("Cuando me llaman para exponer, me pongo mal y hago un berrinche.", "baja_autoestima,mala_conducta"),
    ("Me burlo de otros porque no quiero que se fijen en mis errores.", "baja_autoestima,mala_conducta"),
    ("Dije algo grosero para que los demás no noten que estoy inseguro.", "baja_autoestima,mala_conducta"),
    ("No me gusta que me miren, así que actúo mal para que me dejen solo.", "baja_autoestima,mala_conducta"),
    ("Me escondo y lanzo cosas cuando me siento menos que los demás.", "baja_autoestima,mala_conducta"),

    # === DEPRESIÓN + BAJA AUTOESTIMA + MALA CONDUCTA ===
    ("Estoy tan vacío que grité, lloré y rompí mis juguetes.", "depresion,baja_autoestima,mala_conducta"),
    ("Me odio tanto que le pegué a mi muñeca y lloré después.", "depresion,baja_autoestima,mala_conducta"),
    ("Me siento un fracaso y por eso insulté a mi profesor.", "depresion,baja_autoestima,mala_conducta"),
    ("Nada tiene sentido, así que rayé las paredes y me encerré.", "depresion,baja_autoestima,mala_conducta"),
    ("Me puse tan mal que tiré mi comida y luego lloré solo.", "depresion,baja_autoestima,mala_conducta"),
    ("Odio todo de mí, así que rompí mi cuaderno y no hablé con nadie.", "depresion,baja_autoestima,mala_conducta"),
    ("Estoy harto de sentirme inútil, por eso empujé a todos.", "depresion,baja_autoestima,mala_conducta"),
    ("No soporto lo que siento, así que rompí mi tarea y grité a todos.", "depresion,baja_autoestima,mala_conducta"),
    ("Me cuesta respirar de tristeza y lancé mi mochila por la ventana.", "depresion,baja_autoestima,mala_conducta"),
    ("Pensé que era una molestia, así que me encerré y tiré todo al suelo.", "depresion,baja_autoestima,mala_conducta"),

    ("Siento que no sirvo para nada y ya no me dan ganas de levantarme.", "depresion,baja_autoestima"),
    ("No veo sentido a nada, y sé que soy un estorbo para todos.", "depresion,baja_autoestima"),
    ("Me miro al espejo y me odio. Además, estoy siempre triste.", "depresion,baja_autoestima"),
    ("Pienso que todos estarían mejor sin mí, porque no valgo nada.", "depresion,baja_autoestima"),
    ("Me cuesta respirar, y encima no soy bueno en nada.", "depresion,baja_autoestima"),
    ("A veces solo quiero desaparecer porque no aporto nada a nadie.", "depresion,baja_autoestima"),
    ("Estoy cansado de fingir que estoy bien cuando por dentro me siento basura.", "depresion,baja_autoestima"),
    ("Soy una decepción para todos, no puedo hacer nada bien.", "depresion,baja_autoestima"),
    ("Siento que nadie me entiende, y quizás sea porque no valgo la pena.", "depresion,baja_autoestima"),
    ("No quiero hacer nada, no puedo hacer nada, y no soy nadie.", "depresion,baja_autoestima"),

    ("Cada día me cuesta más fingir que estoy bien, y no me soporto.", "depresion,baja_autoestima"),
    ("Cuando hablo siento que solo digo tonterías, mejor sería callarme siempre.", "depresion,baja_autoestima"),
    ("No tengo motivación, todo me parece inútil y yo también lo soy.", "depresion,baja_autoestima"),
    ("Estoy solo, pero es lógico, nadie quiere estar con alguien como yo.", "depresion,baja_autoestima"),
    ("No quiero molestar a nadie más con mi existencia.", "depresion,baja_autoestima"),
    ("Todo me sale mal, siempre decepciono a todos.", "depresion,baja_autoestima"),
    ("Mi cabeza me dice todo el tiempo que soy un fracaso.", "depresion,baja_autoestima"),
    ("Cuando sonrío es solo para que no me hagan preguntas, porque por dentro estoy roto.",
     "depresion,baja_autoestima"),
    ("No confío en mí mismo, y eso me hace sentir inútil.", "depresion,baja_autoestima"),
    ("Cada vez que fallo me convenzo más de que soy un error.", "depresion,baja_autoestima"),

    ("Me siento invisible y al mismo tiempo una carga para todos.", "depresion,baja_autoestima"),
    ("Estoy tan vacío que ya no siento ni tristeza, solo cansancio.", "depresion,baja_autoestima"),
    ("Me frustro con facilidad porque siento que soy estúpido.", "depresion,baja_autoestima"),
    ("Evito hablar con los demás porque creo que no valgo su tiempo.", "depresion,baja_autoestima"),
    ("No tengo energía para nada, y además soy un desastre en todo.", "depresion,baja_autoestima"),
    ("Odio cómo me veo, cómo hablo, cómo soy. Todo.", "depresion,baja_autoestima"),
    ("Me gustaría tener confianza, pero sé que siempre seré inseguro.", "depresion,baja_autoestima"),
    ("No soporto estar conmigo mismo, pero tampoco quiero molestar a nadie más.", "depresion,baja_autoestima"),
    ("Siempre siento que estorbo cuando estoy en un grupo.", "depresion,baja_autoestima"),
    ("No me atrevo a pedir ayuda porque siento que no la merezco.", "depresion,baja_autoestima"),

    ("Estoy atrapado en una tristeza que no puedo explicar y nadie lo nota.", "depresion,baja_autoestima"),
    ("A veces me pregunto si las cosas serían mejores sin mí.", "depresion,baja_autoestima"),
    ("Me esfuerzo pero nunca es suficiente, y eso me destruye por dentro.", "depresion,baja_autoestima"),
    ("Me siento inferior todo el tiempo, incluso cuando nadie me critica.", "depresion,baja_autoestima"),
    ("No soy capaz de ver algo bueno en mí mismo.", "depresion,baja_autoestima"),
    ("Siento que mi familia estaría mejor si yo no existiera.", "depresion,baja_autoestima"),
    ("No tengo metas porque sé que no voy a lograr nada.", "depresion,baja_autoestima"),
    ("Nadie se fija en mí, y cuando lo hacen es para decirme que estoy mal.", "depresion,baja_autoestima"),
    ("Me gustaría ser otra persona, cualquiera menos yo.", "depresion,baja_autoestima"),
    ("Cada vez que me equivoco, escucho una voz dentro que me insulta.", "depresion,baja_autoestima"),

    ("Aunque me digan cosas buenas, no las creo porque sé que no son verdad.", "depresion,baja_autoestima"),
    ("Me encierro en mi cuarto porque no quiero que nadie me vea como soy.", "depresion,baja_autoestima"),
    ("Cuando intento hablar de lo que siento, me siento ridículo.", "depresion,baja_autoestima"),
    ("No tengo ilusiones, porque todo lo que deseo parece imposible para mí.", "depresion,baja_autoestima"),
    ("No entiendo por qué estoy tan triste todo el tiempo, pero me lo merezco.", "depresion,baja_autoestima"),
    ("Estoy cansado de fingir que soy fuerte, cuando en realidad no puedo con nada.", "depresion,baja_autoestima"),
    ("Ya no espero nada de nadie, ni de mí mismo.", "depresion,baja_autoestima"),
    ("Siento que nunca seré suficiente para que alguien me quiera.", "depresion,baja_autoestima"),
    ("Mi vida es aburrida, vacía, y yo soy igual.", "depresion,baja_autoestima"),
    ("Solo quiero dormir para no pensar en lo mucho que me odio.", "depresion,baja_autoestima"),

]

nlp = spacy.load("es_core_news_lg")
def limpiar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r'\d+', '', texto)  # eliminar números
    texto = re.sub(r'[^\w\s]', '', texto)  # eliminar signos de puntuación
    doc = nlp(texto)
    palabras_limpias = [
        token.lemma_ for token in doc
        if token.text not in STOP_WORDS and not token.is_punct and not token.is_space
    ]
    return ' '.join(palabras_limpias)
df_expandido = pd.DataFrame(datos, columns=['texto_transcripcion', 'etiqueta'])
df_expandido['texto_limpio'] = df_expandido['texto_transcripcion'].apply(limpiar_texto)


print(f"Total de registros: {len(df_expandido)}")
print(f"\nDistribución de etiquetas:")
print(df_expandido['etiqueta'].value_counts().sort_index())


etiquetas_simples = df_expandido[~df_expandido['etiqueta'].str.contains(',')]['etiqueta'].value_counts()
etiquetas_combinadas = df_expandido[df_expandido['etiqueta'].str.contains(',')]['etiqueta'].value_counts()

print(f"\nETIQUETAS SIMPLES")
for etiqueta, count in etiquetas_simples.items():
    print(f"{etiqueta}: {count}")

print(f"\nETIQUETAS COMBINADAS")
for etiqueta, count in etiquetas_combinadas.items():
    print(f"{etiqueta}: {count}")

# GUARDAR COMO CSV
ruta_guardado = os.path.join('..', 'dataset', 'dataset_salud_mental.csv')
df_expandido.to_csv(ruta_guardado, index=False, encoding='utf-8')
print(f"\n✅ Dataset guardado como 'dataset_salud_mental.csv'")

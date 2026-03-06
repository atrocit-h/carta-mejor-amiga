import streamlit as st
st.set_page_config(page_title="para mi mejor amiga ericka", page_icon="❤🌹")
st.markdown("<h1 style=’text-align: center; color #ff4b4;’>🔐 pregunta muy importante🔥🔥🔥</h1>",unsafe_allow_html=True)
pin = st.text_input("sabias que eres mi mejor amiga? ", type="password")
if pin.lower() ==  "si":
    st.balloons()
    st.success("esooo, me alegra saber que lo sepas y que en verdad me importas mucho💖")
    st.markdown("""<div style="background-color:#d4edda; padding 20px; border-radius: 15px; border: 2px; dashed #ff69b4; text-align: center;">
        <h2 style="color: #d1105a;">💌 LEELOOOOOOOO😛😛</h2>
        <p style="font-size: 18px; color: black;">
                "Ericka esto es pa ti: la verdad es que te quiero muchisimo y valoro que estes en mi vida. No se si te das cuenta, pero muchas veces cuando estoy aburrido, triste, o simplemente cuando pasa algo en mi dia, eres una de las primeras personas que pienso paracontarselo. <br> gracias por escucharme cuando hablo de cualquier cosa, aunque a veces sean tonterias o cosas sin sentido. </b> 
            <b>gracias por las risas, por los momentos en los que hacemos que un dia normal se vuelva divertido, y por quedarte cuando las cosas van muy bien. tenerte como amiga es lo mejor que me ha dado el mundo, y por eso te aprecio mucho. Tambien quiero que sepas que puedes contar conmigo para lo que sea. si algun dia te sientes triste, enojada(siemper), sin razones de vivir o simplemente necesitas hablar con alguien, yo voy a estar ahi para escucharte igual que tu lo haces conmigo. A veces la vida cambia rapido y la gente va y viene, preo hay amistades que se quedn y yo quiero que tu te quedes para siempre en mi vida.  </b>
                <b>En serio te aprecio mucho erick a </b>
                </p>
                <span style="font-size:50px;">💗</span>
                </div>
                """, unsafe_allow_html=True)
elif pin != "":
    st.error("COMO QUE NO SABIAS MALDITA BICHHH😡😡😡")
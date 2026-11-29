#version 330 core
// [REQUISITO] FRAGMENT SHADER
// [DESAFIO ADICIONAL] EFEITO COM SHADER: personagem fica vermelho (pulsando) ao levar dano

in vec2 t;

uniform sampler2D textura;
uniform float opacidade;            // 1 = normal, 0 = invisível
uniform float vermelho;             // força do efeito de dano: 0 = cor normal, 1 = bem vermelho
uniform float tempo;                // relógio do jogo, em segundos
uniform float pulsos_do_vermelho;   // quantas vezes por segundo o vermelho pulsa

out vec4 saida;

void main() {
    vec4 cor = texture(textura, t);
    vec3 rgb = cor.rgb;

    if (vermelho > 0.0) {
        // o vermelho pulsa: vai de 40% até 100% da força, seguindo um seno do tempo
        float pulso = 0.5 + 0.5 * sin(tempo * pulsos_do_vermelho * 6.2832);
        float forca = vermelho * (0.4 + 0.6 * pulso);

        // brilho do pixel (escuro = contorno e sombra), para o desenho continuar aparecendo
        float brilho = dot(rgb, vec3(0.30, 0.59, 0.11));
        vec3 cor_vermelha = vec3(1.0, 0.15, 0.10) * (0.35 + 0.85 * brilho);

        // mistura a cor da textura com o vermelho
        rgb = mix(rgb, cor_vermelha, forca);
    }

    saida = vec4(rgb, cor.a * opacidade);
}

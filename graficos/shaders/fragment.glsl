#version 330 core
// [REQUISITO] FRAGMENT SHADER

in vec2 t;

uniform sampler2D textura;
uniform float opacidade;   // 1 = normal, 0 = invisível

out vec4 saida;

void main() {
    vec4 cor = texture(textura, t);
    saida = vec4(cor.rgb, cor.a * opacidade);
}

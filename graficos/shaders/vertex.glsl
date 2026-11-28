#version 330 core
// [REQUISITO] VERTEX SHADER

layout (location = 0) in vec2 pos;
layout (location = 1) in vec2 uv;

uniform mat4 modelo;    // translação * rotação * escala do objeto
uniform mat4 projecao;  // projeção ortográfica

out vec2 t;

void main() {
    gl_Position = projecao * modelo * vec4(pos, 0.0, 1.0);
    t = uv;
}

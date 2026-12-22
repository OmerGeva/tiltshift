// The DOM library types the WebGPU objects but not these constants.
declare const GPUBufferUsage:Record<'COPY_DST'|'INDEX'|'VERTEX'|'UNIFORM'|'STORAGE'|'INDIRECT',number>;
declare const GPUTextureUsage:Record<'COPY_DST'|'TEXTURE_BINDING'|'RENDER_ATTACHMENT',number>;
declare const GPUShaderStage:Record<'VERTEX'|'FRAGMENT'|'COMPUTE',number>;

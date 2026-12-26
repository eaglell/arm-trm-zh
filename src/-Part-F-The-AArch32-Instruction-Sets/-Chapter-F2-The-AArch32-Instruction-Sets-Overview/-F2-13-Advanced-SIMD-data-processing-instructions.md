#### ​F2.13 Advanced SIMD data-processing
instructions

#### F2.13 Advanced SIMD data-processing instructions

Advanced SIMD data-processing instructions process registers containing vectors of elements of the same type packed together, enabling the same operation to be performed on multiple items in parallel.

Instructions operate on vectors held in 64-bit or 128-bit registers. <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions?lang=en#fig_cihjhccd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions?lang=en#fig_cihjhccd">Figure F2-2</a> shows an operation on two 64-bit operand vectors, generating a 64-bit vector result.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions?lang=en#fig_cihjhccd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions?lang=en#fig_cihjhccd">Figure F2-2</a> and other similar figures show 64-bit vectors that consist of four 16-bit elements, and 128-bit vectors that consist of four 32-bit elements. Other element sizes produce similar figures, but with 1, 2, 8, or 16 operations performed in parallel instead of 4.

<div id="fig_cihjhccd" class="documents-fignone">

<div>

<span class="documents-figcap">Figure F2-2 Advanced SIMD instruction operating on 64-bit registers</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f4c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f4c" alt="Advanced SIMD instruction operating on 64-bit registers" />

</div>

Many Advanced SIMD instructions have variants that produce vectors of elements double the size of the inputs. In this case, the number of elements in the result vector is the same as the number of elements in the operand vectors, but each element, and the whole vector, is double the size.

<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions?lang=en#fig_cihejghj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions?lang=en#fig_cihejghj">Figure F2-3</a> shows an example of an Advanced SIMD instruction operating on 64-bit registers, and generating a 128-bit result.

<div id="fig_cihejghj" class="documents-fignone">

<div>

<span class="documents-figcap">Figure F2-3 Advanced SIMD instruction producing wider result</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a34b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a34b" alt="Advanced SIMD instruction producing wider result" />

</div>

There are also Advanced SIMD instructions that have variants that produce vectors containing elements half the size of the inputs. <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions?lang=en#fig_cihfebhe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions?lang=en#fig_cihfebhe">Figure F2-4</a> shows an example of an Advanced SIMD instruction operating on one 128-bit register, and generating a 64-bit result.

<div id="fig_cihfebhe" class="documents-fignone">

<div>

<span class="documents-figcap">Figure F2-4 Advanced SIMD instruction producing narrower result</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b05a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b05a" alt="Advanced SIMD instruction producing narrower result" />

</div>

Some Advanced SIMD instructions do not conform to these standard patterns. Their operation patterns are described in the individual instruction descriptions.

Advanced SIMD instructions that perform floating-point arithmetic use the Arm standard floating-point arithmetic defined in <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support?lang=en#cfifbffd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support?lang=en#cfifbffd">Floating-point support</a>.

The following sections summarize the Advanced SIMD data-processing instructions:

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-1-Advanced-SIMD-parallel-addition-and-subtraction?lang=en#chdhdeii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-1-Advanced-SIMD-parallel-addition-and-subtraction?lang=en#chdhdeii">Advanced SIMD parallel addition and subtraction</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-2-Bitwise-Advanced-SIMD-data-processing-instructions?lang=en#babjjjcd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-2-Bitwise-Advanced-SIMD-data-processing-instructions?lang=en#babjjjcd">Bitwise Advanced SIMD data-processing instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-3-Advanced-SIMD-comparison-instructions?lang=en#babjjbhb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-3-Advanced-SIMD-comparison-instructions?lang=en#babjjbhb">Advanced SIMD comparison instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-4-Advanced-SIMD-shift-instructions?lang=en#cegdcegi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-4-Advanced-SIMD-shift-instructions?lang=en#cegdcegi">Advanced SIMD shift instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-5-Advanced-SIMD-multiply-instructions?lang=en#babgbida" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-5-Advanced-SIMD-multiply-instructions?lang=en#babgbida">Advanced SIMD multiply instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-6-Advanced-SIMD-dot-product-instructions?lang=en#cegcdidf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-6-Advanced-SIMD-dot-product-instructions?lang=en#cegcdidf">Advanced SIMD dot product instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-10-Miscellaneous-Advanced-SIMD-data-processing-instructions?lang=en#babhjdbb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-10-Miscellaneous-Advanced-SIMD-data-processing-instructions?lang=en#babhjdbb">Miscellaneous Advanced SIMD data-processing instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-8-Advanced-SIMD-BFloat16-instructions?lang=en#cegbbhfe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-8-Advanced-SIMD-BFloat16-instructions?lang=en#cegbbhfe">Advanced SIMD BFloat16 instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-9-Advanced-SIMD-matrix-multiply-instructions?lang=en#cegedfbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-9-Advanced-SIMD-matrix-multiply-instructions?lang=en#cegedfbi">Advanced SIMD matrix multiply instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-11-The-Cryptographic-Extension-in-AArch32-state?lang=en#aa32_crypto_extension" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-11-The-Cryptographic-Extension-in-AArch32-state?lang=en#aa32_crypto_extension">The Cryptographic Extension in AArch32 state</a>.

<!-- -->

<!-- -->

<!-- -->

<!-- -->

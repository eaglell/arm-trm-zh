##### ​E1.3.1 The SIMD and floating-point register
file

##### E1.3.1 The SIMD and floating-point register file

The Advanced SIMD and floating-point instructions use the same register file, which comprises 32 registers. This is distinct from the register file that holds the general-purpose registers and the PC.

The Advanced SIMD and floating-point views of the register file are different. The following sections describe these different views. <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-1-The-SIMD-and-floating-point-register-file?lang=en#fig_cjabcgai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-1-The-SIMD-and-floating-point-register-file?lang=en#fig_cjabcgai">Figure E1-1</a> shows the views of the register file, and the way the word, doubleword, and quadword registers overlap.

###### E1.3.1.1 Advanced SIMD views of the register file

Advanced SIMD can view this register file as:

- Sixteen 128-bit quadword registers, `Q0-Q15`.

- Thirty-two 64-bit doubleword registers, `D0-D31`.

These views can be used simultaneously. For example, a program might hold 64-bit vectors in `D0` and `D1` and a 128-bit vector in `Q1`.

###### E1.3.1.2 Floating-point views of the register file

The Advanced SIMD and floating-point register file consists of thirty-two doubleword registers, which can be viewed as:

- Thirty-two 64-bit doubleword registers, `D0-D31`. This view is also available to Advanced SIMD instructions.

- Thirty-two 32-bit single word registers, `S0-S31`. Only half of the set is accessible in this view.

> #### Note
>
> In AArch32 state, half-precision floating point values are always represented using the bottom 16 bits of a single word register, `S0-S31`. When a half-precision value is written to a single word register, the top 16 bits of that register are set to 0.

The two views can be used simultaneously.

###### E1.3.1.3 SIMD and Floating-point register file mapping onto registers

<a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-1-The-SIMD-and-floating-point-register-file?lang=en#fig_cjabcgai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-1-The-SIMD-and-floating-point-register-file?lang=en#fig_cjabcgai">Figure E1-1</a> shows the different views of the SIMD and floating-point register file, and the relationship between them.

<div id="fig_cjabcgai" class="documents-fignone">

<div>

<span class="documents-figcap">Figure E1-1 SIMD and floating-point register file, AArch32 operation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a47b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a47b" alt="SIMD and floating-point register file, AArch32 operation" />

</div>

The mapping between the registers is as follows:

- `S<2n>` maps to the least significant half of `D<n>.`

- `S<2n+1>` maps to the most significant half of `D<n>`.

- `D<2n>` maps to the least significant half of `Q<n>`.

- `D<2n+1>` maps to the most significant half of `Q<n>`.

For example, software can access the least significant half of the elements of a vector in `Q6` by referring to `D12`, and the most significant half of the elements by referring to `D13`.

###### E1.3.1.4 Pseudocode description of the SIMD and Floating-point register file

The array `_Dclone`, accessors <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-140-S?lang=en#asl_accessor_s_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-140-S?lang=en#asl_accessor_s_1"><code>S</code></a>`()`, and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-124-D?lang=en#asl_accessor_d_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-124-D?lang=en#asl_accessor_d_1"><code>D</code></a>`()` provide the `S0`-`S31`, `D0`-`D31`, and `Q0`-`Q15` views of the Advanced SIMD and floating-point registers. The array `_Dclone` is used to hold a copy of the Advanced SIMD and VFP registers.

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-125-Din?lang=en#asl_func_din_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-125-Din?lang=en#asl_func_din_1"><code>Din</code></a>`()` function returns a doubleword register from the `_Dclone` copy of the SIMD and Floating-point register file, and the <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-134-Qin?lang=en#asl_func_qin_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-134-Qin?lang=en#asl_func_qin_1"><code>Qin</code></a>`()` function returns a quadword register from that register file.

> #### Note
>
> The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-90-CheckAdvSIMDEnabled?lang=en#asl_func_checkadvsimdenabled_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-90-CheckAdvSIMDEnabled?lang=en#asl_func_checkadvsimdenabled_0"><code>CheckAdvSIMDEnabled</code></a>`()` function copies the <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-124-D?lang=en#asl_accessor_d_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-124-D?lang=en#asl_accessor_d_1"><code>D</code></a>`()` register file to `_Dclone`, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-22-Configurable-instruction-controls/-G1-22-7-Pseudocode-description-of-configurable-instruction-enables--disables--and-traps?lang=en#cihdiebj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-22-Configurable-instruction-controls/-G1-22-7-Pseudocode-description-of-configurable-instruction-enables--disables--and-traps?lang=en#cihdiebj">Pseudocode description of enabling SIMD and floating-point functionality</a>.

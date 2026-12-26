##### ​C8.2.131 DUP
(immediate)

##### C8.2.131 DUP (immediate)

Broadcast signed immediate to vector elements (unpredicated)

This instruction unconditionally broadcasts the signed integer immediate into each element of the destination vector. This instruction is unpredicated.

The immediate operand is a signed value in the range -128 to +127, and for element widths of 16 bits or higher it may also be a signed multiple of 256 in the range -32768 to +32512 (excluding 0).

The immediate is encoded in 8 bits with an optional left shift by 8. The preferred disassembly when the shift option is specified is “`#<imm>, LSL #8`”. However, an assembler and disassembler may also allow use of the shifted 16-bit value unless the immediate is 0 and the shift amount is 8, which must be unambiguously described as “`#0, LSL #8`”.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-472-MOV--immediate--unpredicated-?lang=en#isa_mov_dup_z_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-472-MOV--immediate--unpredicated-?lang=en#isa_mov_dup_z_i">MOV (immediate, unpredicated)</a>.

This instruction is used by the pseudo-instruction <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-249-FMOV--zero--unpredicated-?lang=en#isa_fmov_dup_z_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-249-FMOV--zero--unpredicated-?lang=en#isa_fmov_dup_z_i">FMOV (zero, unpredicated)</a>.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d0a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d0a" />

</div>

###### Encoding

<div>

    DUP  <Zd>.<T>, #<imm>{, <shift>}

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size::sh == ‘001’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = UInt(Zd);
    var imm : integer = SInt(imm8);
    if sh == ‘1’ then imm = imm << 8; end;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_dup_z_i_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_dup_z_i_t__28">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<imm\>  
<a href="" id="isa_dup_z_i_imm__46">​</a>

Is a signed immediate in the range -128 to 127, encoded in the “imm8” field.

<!-- -->

\<shift\>  
<a href="" id="isa_dup_z_i_shift__10">​</a>

Is the optional left shift to apply to the immediate, defaulting to LSL \#0 and encoded in “sh”:

| **sh** | **\<shift\>** |
|--------|---------------|
| `0`    | `LSL #0`      |
| `1`    | `LSL #8`      |

###### Alias Conditions

| **Alias**                       | **Is preferred when** |
|---------------------------------|-----------------------|
| `FMOV (zero, unpredicated)`     | `Never`               |
| `MOV (immediate, unpredicated)` | `Unconditionally`     |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let result : bits(VL) = Replicate{VL}(imm[esize-1:0]);
    Z{VL}(d) = result;

</div>

##### ​C8.2.123 CPY
(immediate, merging)

##### C8.2.123 CPY (immediate, merging)

Copy signed integer immediate to vector elements (merging)

This instruction copies a signed integer immediate to each Active element in the destination vector. Inactive elements in the destination vector register remain unmodified.

The immediate operand is a signed value in the range -128 to +127, and for element widths of 16 bits or higher it may also be a signed multiple of 256 in the range -32768 to +32512 (excluding 0).

The immediate is encoded in 8 bits with an optional left shift by 8. The preferred disassembly when the shift option is specified is “`#<imm>, LSL #8`”. However, an assembler and disassembler may also allow use of the shifted 16-bit value unless the immediate is 0 and the shift amount is 8, which must be unambiguously described as “`#0, LSL #8`”.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-469-MOV--immediate--merging-?lang=en#isa_mov_cpy_z_p_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-469-MOV--immediate--merging-?lang=en#isa_mov_cpy_z_p_i">MOV (immediate, merging)</a>.

This instruction is used by the pseudo-instruction <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-248-FMOV--zero--predicated-?lang=en#isa_fmov_cpy_z_p_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-248-FMOV--zero--predicated-?lang=en#isa_fmov_cpy_z_p_i">FMOV (zero, predicated)</a>.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89af3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89af3" />

</div>

###### Encoding

<div>

    CPY  <Zd>.<T>, <Pg>/M, #<imm>{, <shift>}

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size::sh == ‘001’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let d : integer = UInt(Zd);
    let merging : boolean = TRUE;
    var imm : integer = SInt(imm8);
    if sh == ‘1’ then imm = imm << 8; end;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_cpy_z_p_i_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_cpy_z_p_i_t__28">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_cpy_z_p_i_pg__2">​</a>

Is the name of the governing scalable predicate register, encoded in the “Pg” field.

<!-- -->

\<imm\>  
<a href="" id="isa_cpy_z_p_i_imm__46">​</a>

Is a signed immediate in the range -128 to 127, encoded in the “imm8” field.

<!-- -->

\<shift\>  
<a href="" id="isa_cpy_z_p_i_shift__10">​</a>

Is the optional left shift to apply to the immediate, defaulting to LSL \#0 and encoded in “sh”:

| **sh** | **\<shift\>** |
|--------|---------------|
| `0`    | `LSL #0`      |
| `1`    | `LSL #8`      |

###### Alias Conditions

| **Alias**                  | **Is preferred when** |
|----------------------------|-----------------------|
| `FMOV (zero, predicated)`  | `Never`               |
| `MOV (immediate, merging)` | `Unconditionally`     |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let dest : bits(VL) = if merging then Z{VL}(d) else Zeros{VL};
    var result : bits(VL);
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, esize) then
            result = SetElem{VL, esize}(result, e, imm[esize-1:0]);
        else
            let destelt : bits(esize) = GetElem{esize, VL}(dest, e);
            result = SetElem{VL, esize}(result, e, destelt);
        end;
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of this instruction.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.

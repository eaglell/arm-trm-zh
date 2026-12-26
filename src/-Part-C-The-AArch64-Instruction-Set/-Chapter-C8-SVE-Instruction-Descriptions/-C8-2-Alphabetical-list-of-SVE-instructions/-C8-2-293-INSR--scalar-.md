##### ​C8.2.293 INSR
(scalar)

##### C8.2.293 INSR (scalar)

Insert general-purpose register in shifted vector

This instruction shifts the destination vector left by one element, and then places a copy of the least-significant bits of the general-purpose register in element 0 of the destination vector. This instruction is unpredicated.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed897fb?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed897fb" />

</div>

###### Encoding

<div>

    INSR  <Zdn>.<T>, <R><m>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let dn : integer = UInt(Zdn);
    let m : integer = UInt(Rm);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_insr_z_r_zdn__2">​</a>

Is the name of the source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_insr_z_r_t__59">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<R\>  
<a href="" id="isa_insr_z_r_r__8">​</a>

Is a width specifier, encoded in “size”:

| **size** | **\<R\>** |
|----------|-----------|
| `00`     | `W`       |
| `01`     | `W`       |
| `10`     | `W`       |
| `11`     | `X`       |

<!-- -->

\<m\>  
<a href="" id="isa_insr_z_r_m__3">​</a>

Is the number \[0-30\] of the source general-purpose register or the name ZR (31), encoded in the “Rm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let dest : bits(VL) = Z{VL}(dn);
    let src : bits(esize) = X{esize}(m);
    Z{VL}(dn) = dest[(VL-esize)-1:0] :: src;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.

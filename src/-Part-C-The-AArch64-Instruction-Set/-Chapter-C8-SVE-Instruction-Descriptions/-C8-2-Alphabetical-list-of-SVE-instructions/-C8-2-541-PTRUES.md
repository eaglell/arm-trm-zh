##### ​C8.2.541
PTRUES

##### C8.2.541 PTRUES

Initialize predicate from named constraint and set the condition flags

This instruction sets elements of the destination predicate to true if the element number satisfies the named predicate constraint, or to false otherwise. If the constraint specifies more elements than are available at the current vector length, then all elements of the destination predicate are set to false.

The named predicate constraint limits the number of Active elements in a single predicate to:

- A fixed number (VL1 to VL256)
- The largest power of two (POW2)
- The largest multiple of three or four (MUL3 or MUL4)
- All available, implicitly a multiple of two (ALL).

Unspecified or out of range constraint encodings generate an empty predicate or zero element count rather than Undefined Instruction exception. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

###### Setting the condition flags

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab05?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab05" />

</div>

###### Encoding

<div>

    PTRUES  <Pd>.<T>{, <pattern>}

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = UInt(Pd);
    let pat : bits(5) = pattern;

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_ptrues_p_s_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<T\>  
<a href="" id="isa_ptrues_p_s_t__71">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<pattern\>  
<a href="" id="isa_ptrues_p_s_pattern">​</a>

Is the optional pattern specifier, defaulting to ALL, encoded in “pattern”:

| **pattern** | **\<pattern\>** |
|-------------|-----------------|
| `00000`     | `POW2`          |
| `00001`     | `VL1`           |
| `00010`     | `VL2`           |
| `00011`     | `VL3`           |
| `00100`     | `VL4`           |
| `00101`     | `VL5`           |
| `00110`     | `VL6`           |
| `00111`     | `VL7`           |
| `01000`     | `VL8`           |
| `01001`     | `VL16`          |
| `01010`     | `VL32`          |
| `01011`     | `VL64`          |
| `01100`     | `VL128`         |
| `01101`     | `VL256`         |
| `0111x`     | `#uimm5`        |
| `101x1`     | `#uimm5`        |
| `10110`     | `#uimm5`        |
| `1x0x1`     | `#uimm5`        |
| `1x010`     | `#uimm5`        |
| `1xx00`     | `#uimm5`        |
| `11101`     | `MUL4`          |
| `11110`     | `MUL3`          |
| `11111`     | `ALL`           |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let count : integer = DecodePredCount(pat, esize);
    var result : bits(PL);
    let psize : integer{} = esize DIV 8;
    for e = 0 to elements-1 do
        let pbit : bit = if e < count then ‘1’ else ‘0’;
        result = SetElem{PL, psize}(result, e, ZeroExtend{psize}(pbit));
    end;
    PSTATE.[N,Z,C,V] = PredTest{PL}(result, result, esize);
    P{PL}(d) = result;

</div>

###### Operational Information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the NZCV condition flags written by this instruction might be significantly delayed.

##### ​C6.2.324 RCWCAS, RCWCASA, RCWCASAL,
RCWCASL

##### C6.2.324 RCWCAS, RCWCASA, RCWCASAL, RCWCASL

Read check write compare and swap doubleword in memory

This instruction reads a 64-bit doubleword from memory, and compares it against the value held in a register. If the comparison is equal, the value in a second register is conditionally written to memory. Storing back to memory is conditional on RCW Checks. If the compare fails or the RCW Checks fail, the architecture permits writing the value read from the location to memory. If the write is performed, the read and the write occur atomically such that no other modification of the memory location can take place between the read and the write. This instruction updates the condition flags based on the result of the update of memory.

- If the destination register is not `XZR`, `RCWCASA` and `RCWCASAL` load from memory with acquire semantics.
  - `RCWCASL` and `RCWCASAL` store to memory with release semantics.
  - `RCWCAS` has neither acquire nor release semantics.

> #### Note
>
> This instruction is for performing atomic updates of translation table entries and not for general use.

###### Integer

###### (FEAT_THE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2f7?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2f7" />

</div>

###### Encoding for the RCWCAS variant

Applies when `(A == '0' && R == '0')`

<div>

    RCWCAS  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Encoding for the RCWCASA variant

Applies when `(A == '1' && R == '0')`

<div>

    RCWCASA  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Encoding for the RCWCASAL variant

Applies when `(A == '1' && R == '1')`

<div>

    RCWCASAL  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Encoding for the RCWCASL variant

Applies when `(A == '0' && R == '1')`

<div>

    RCWCASL  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_THE) then EndOfDecode(Decode_UNDEF); end;
    let s : integer{} = UInt(Rs);
    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let soft : boolean = FALSE;
    let acquire : boolean = A == ‘1’ && s != 31;
    let release : boolean = R == ‘1’;
    let tagchecked : boolean = n != 31;

</div>

###### Assembler Symbols

\<Xs\>  
<a href="" id="isa_rcwcas_xsorxzr__4">​</a>

Is the 64-bit name of the general-purpose register to be compared and loaded, encoded in the “Rs” field.

<!-- -->

\<Xt\>  
<a href="" id="isa_rcwcas_xtorxzr__10">​</a>

Is the 64-bit name of the general-purpose register to be conditionally stored, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_rcwcas_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

###### Operation

<div>

    if IsD128Enabled(PSTATE.EL) then Undefined(); end;
    var address : bits(64);
    let newdata : bits(64) = X{64}(t);
    let compdata : bits(64) = X{64}(s);
    var readdata : bits(64);
    var nzcv : bits(4);
    let accdesc : AccessDescriptor = CreateAccDescRCW(MemAtomicOp_CAS, soft, acquire,
                                                      release, tagchecked, t, s);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    (nzcv, readdata) = MemAtomicRCW{64}(address, compdata, newdata, accdesc);
    PSTATE.[N,Z,C,V] = nzcv;
    X{64}(s) = readdata;   // Return the old value when s!=31

</div>

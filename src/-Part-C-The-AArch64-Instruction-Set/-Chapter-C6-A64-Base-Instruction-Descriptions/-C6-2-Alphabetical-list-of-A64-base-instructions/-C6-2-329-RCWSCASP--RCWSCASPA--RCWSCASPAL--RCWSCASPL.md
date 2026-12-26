##### ​C6.2.329
RCWSCASP, RCWSCASPA, RCWSCASPAL, RCWSCASPL

##### C6.2.329 RCWSCASP, RCWSCASPA, RCWSCASPAL, RCWSCASPL

Read check write software compare and swap quadword in memory

This instruction reads a 128-bit quadword from memory, and compares it against the value held in a pair of registers. If the comparison is equal, the value in a second pair of registers is conditionally written to memory. Storing back to memory is conditional on RCW Checks and RCWS Checks. If the compare fails, the RCW Checks fail, or the RCWS Checks fail, the architecture permits writing the value read from the location to memory. If the write is performed, the read and the write occur atomically such that no other modification of the memory location can take place between the read and the write. This instruction updates the condition flags based on the result of the update of memory.

- `RCWSCASPA` and `RCWSCASPAL` load from memory with acquire semantics.
  - `RCWSCASPL` and `RCWSCASPAL` store to memory with release semantics.
  - `RCWSCASP` has neither acquire nor release semantics.

> #### Note
>
> This instruction is for performing atomic updates of translation table entries and not for general use.

###### Integer

###### (FEAT_D128 && FEAT_THE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fd6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fd6" />

</div>

###### Encoding for the RCWSCASP variant

Applies when `(A == '0' && R == '0')`

<div>

    RCWSCASP  <Xs>, <X(s+1)>, <Xt>, <X(t+1)>, [<Xn|SP>]

</div>

###### Encoding for the RCWSCASPA variant

Applies when `(A == '1' && R == '0')`

<div>

    RCWSCASPA  <Xs>, <X(s+1)>, <Xt>, <X(t+1)>, [<Xn|SP>]

</div>

###### Encoding for the RCWSCASPAL variant

Applies when `(A == '1' && R == '1')`

<div>

    RCWSCASPAL  <Xs>, <X(s+1)>, <Xt>, <X(t+1)>, [<Xn|SP>]

</div>

###### Encoding for the RCWSCASPL variant

Applies when `(A == '0' && R == '1')`

<div>

    RCWSCASPL  <Xs>, <X(s+1)>, <Xt>, <X(t+1)>, [<Xn|SP>]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_D128) || !IsFeatureImplemented(FEAT_THE) then
        EndOfDecode(Decode_UNDEF);
    end;
    if Rs[0] == ‘1’ then EndOfDecode(Decode_UNDEF); end;
    if Rt[0] == ‘1’ then EndOfDecode(Decode_UNDEF); end;
    let s : integer{} = UInt(Rs);
    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let acquire : boolean = A == ‘1’;
    let release : boolean = R == ‘1’;
    let soft : boolean = TRUE;
    let tagchecked : boolean = n != 31;

</div>

###### Assembler Symbols

\<Xs\>  
<a href="" id="isa_rcwscasp_xs">​</a>

Is the 64-bit name of the first general-purpose register to be compared and loaded, encoded in the “Rs” field. \<Xs\> must be an even-numbered register.

<!-- -->

\<X(s+1)\>  
<a href="" id="isa_rcwscasp_xsplus1">​</a>

Is the 64-bit name of the second general-purpose register to be compared and loaded.

<!-- -->

\<Xt\>  
<a href="" id="isa_rcwscasp_xt">​</a>

Is the 64-bit name of the first general-purpose register to be conditionally stored, encoded in the “Rt” field. \<Xt\> must be an even-numbered register.

<!-- -->

\<X(t+1)\>  
<a href="" id="isa_rcwscasp_xtplus1__3">​</a>

Is the 64-bit name of the second general-purpose register to be conditionally stored.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_rcwscasp_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

###### Operation

<div>

    if !IsD128Enabled(PSTATE.EL) then Undefined(); end;
    var address : bits(64);
    var newdata : bits(128);
    var compdata : bits(128);
    var readdata : bits(128);
    var nzcv : bits(4);
    let s1 : bits(64) = X{64}(s);
    let s2 : bits(64) = X{64}(s + 1);
    let t1 : bits(64) = X{64}(t);
    let t2 : bits(64) = X{64}(t + 1);
    let accdesc : AccessDescriptor = CreateAccDescRCW(MemAtomicOp_CAS, soft, acquire, release,
                                                      tagchecked, t, t + 1, s, s + 1);
    compdata = if BigEndian(accdesc.acctype) then s1::s2 else s2::s1;
    newdata  = if BigEndian(accdesc.acctype) then t1::t2 else t2::t1;
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    (nzcv, readdata) = MemAtomicRCW{128}(address, compdata, newdata, accdesc);
    PSTATE.[N,Z,C,V] = nzcv;
    if BigEndian(accdesc.acctype) then
        X{64}(s)     = readdata[127:64];
        X{64}(s + 1) = readdata[63:0];
    else
        X{64}(s)     = readdata[63:0];
        X{64}(s + 1) = readdata[127:64];
    end;

</div>

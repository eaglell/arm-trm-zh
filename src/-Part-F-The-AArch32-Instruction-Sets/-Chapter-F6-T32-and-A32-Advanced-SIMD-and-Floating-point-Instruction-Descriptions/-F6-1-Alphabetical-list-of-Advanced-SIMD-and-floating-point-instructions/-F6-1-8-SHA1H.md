##### ​F6.1.8 SHA1H

##### F6.1.8 SHA1H

SHA1 fixed rotate.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-8-SHA1H?lang=en#isa_sha1h_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-8-SHA1H?lang=en#isa_sha1h_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-8-SHA1H?lang=en#isa_sha1h_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-8-SHA1H?lang=en#isa_sha1h_iclass_t1">T1</a>).

###### A1

###### (FEAT_SHA1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8ae?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8ae" />

</div>

###### Encoding

<div>

    SHA1H.32  <Qd>, <Qm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SHA1) then Undefined(); end;
    if size != ‘10’ then Undefined(); end;
    if Vd[0] == ‘1’ || Vm[0] == ‘1’ then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);

</div>

###### T1

###### (FEAT_SHA1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a42e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a42e" />

</div>

###### Encoding

<div>

    SHA1H.32  <Qd>, <Qm>

</div>

###### Decode for this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if !IsFeatureImplemented(FEAT_SHA1) then Undefined(); end;
    if size != ‘10’ then Undefined(); end;
    if Vd[0] == ‘1’ || Vm[0] == ‘1’ then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<Qd\>  
<a href="" id="isa_sha1h_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qm\>  
<a href="" id="isa_sha1h_m_vm__8">​</a>

Is the 128-bit name of the SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckCryptoEnabled32();
        Q(d>>1) = ZeroExtend{128}(ROL(Q(m>>1)[31:0], 30));
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.

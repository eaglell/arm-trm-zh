##### ​J1.2.113 SPESampleSIMDFPLoadStore

##### J1.2.113 SPESampleSIMDFPLoadStore

<div>

    // SPESampleSIMDFPLoadStore()
    // ==========================
    // Sets the subclass of the operation type packet for SIMD & FP
    // load store operations.
    func SPESampleSIMDFPLoadStore(is_load : boolean, scalar : boolean)
    begin
        SPESampleOpAttr.ldst_type = SPELDSTType_SIMDFP;
        SPESampleOpAttr.op_type   = if is_load then SPEOpType_Load else SPEOpType_Store;
        SPESampleOpAttr.is_simd   = !scalar;
        // Scalar operations in SIMD&FP are treated as floating point.
        SPESampleOpAttr.is_floating_point = scalar;
    end;

</div>

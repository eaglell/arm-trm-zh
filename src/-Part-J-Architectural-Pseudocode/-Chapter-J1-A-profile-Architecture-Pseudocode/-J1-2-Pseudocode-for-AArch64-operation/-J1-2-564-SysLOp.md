##### ​J1.2.564 SysLOp

##### J1.2.564 SysLOp

<div>

    // SysLOp()
    // ========
    func SysLOp(op1 : bits(3), CRn : bits(4), CRm : bits(4), op2 : bits(3)) => SystemLOp
    begin
        case op1::CRn::CRm::op2 of
            when ‘000 1100 0011 000’ => return Sysl_GICR;   // CDIA
            when ‘000 1100 0011 001’ => return Sysl_GICR;   // CDNMIA
            otherwise                => return Sysl_SYSL;
        end;
    end;

</div>

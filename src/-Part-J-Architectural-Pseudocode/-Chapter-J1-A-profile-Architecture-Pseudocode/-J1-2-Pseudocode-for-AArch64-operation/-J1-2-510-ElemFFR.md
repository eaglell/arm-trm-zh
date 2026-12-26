##### ​J1.2.510 ElemFFR

##### J1.2.510 ElemFFR

<div>

    // ElemFFR - accessor
    // ==================
    accessor ElemFFR(e : integer, esize : ESize) <=> value : bit
    begin
        getter
            return PredicateElement{MAX_PL}(_FFR, e, esize);
        end;
        setter
            let psize : integer{} = esize DIV 8;
            _FFR[(e * psize) +: psize] = ZeroExtend{psize}(value);
        end;
    end;

</div>

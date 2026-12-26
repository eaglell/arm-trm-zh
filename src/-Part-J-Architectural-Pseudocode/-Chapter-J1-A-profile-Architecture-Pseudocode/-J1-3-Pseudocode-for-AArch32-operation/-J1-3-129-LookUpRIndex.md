##### ​J1.3.129 LookUpRIndex

##### J1.3.129 LookUpRIndex

<div>

    // LookUpRIndex()
    // ==============
    pure func LookUpRIndex(n : integer, mode : bits(5)) => integer
    begin
        assert n >= 0 && n <= 14;
        var result : integer;
        case n of  // Select  index by mode:     usr fiq irq svc abt und hyp
            when  8   => result = RBankSelect(mode,  8, 24, 8, 8, 8, 8, 8);
            when  9   => result = RBankSelect(mode,  9, 25, 9, 9, 9, 9, 9);
            when 10   => result = RBankSelect(mode, 10, 26, 10, 10, 10, 10, 10);
            when 11   => result = RBankSelect(mode, 11, 27, 11, 11, 11, 11, 11);
            when 12   => result = RBankSelect(mode, 12, 28, 12, 12, 12, 12, 12);
            when 13   => result = RBankSelect(mode, 13, 29, 17, 19, 21, 23, 15);
            when 14   => result = RBankSelect(mode, 14, 30, 16, 18, 20, 22, 14);
            otherwise => result = n;
        end;
        return result;
    end;

</div>

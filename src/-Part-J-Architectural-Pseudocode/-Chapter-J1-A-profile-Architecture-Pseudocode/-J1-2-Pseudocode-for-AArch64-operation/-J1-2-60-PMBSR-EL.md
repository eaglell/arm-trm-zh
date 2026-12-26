##### ​J1.2.60 PMBSR_EL

##### J1.2.60 PMBSR_EL

<div>

    // PMBSR_EL - accessor
    // ===================
    accessor PMBSR_EL(el : bits(2)) <=> value : PMBSRType
    begin
        getter
            var r : bits(64);
            case el of
                when EL1  => r = PMBSR_EL1();
                when EL2  => r = PMBSR_EL2();
                when EL3  => r = PMBSR_EL3();
                otherwise => unreachable;
            end;
            return r;
        end;
        setter
            let r : bits(64) = value;
            case el of
                when EL1  => PMBSR_EL1() = r;
                when EL2  => PMBSR_EL2() = r;
                when EL3  => PMBSR_EL3() = r;
                otherwise => unreachable;
            end;
            return;
        end;
    end;

</div>

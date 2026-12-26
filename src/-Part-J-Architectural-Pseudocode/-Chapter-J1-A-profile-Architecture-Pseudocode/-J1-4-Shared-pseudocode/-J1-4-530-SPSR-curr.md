##### ​J1.4.530 SPSR_curr

##### J1.4.530 SPSR_curr

<div>

    // SPSR_curr - accessor
    // ====================
    accessor SPSR_curr() <=> value : bits(32)
    begin
        getter
            var result : bits(32);
            case PSTATE.M of
                when M32_FIQ     => result = SPSR_fiq()[31:0];
                when M32_IRQ     => result = SPSR_irq()[31:0];
                when M32_Svc     => result = SPSR_svc()[31:0];
                when M32_Monitor => result = SPSR_mon()[31:0];
                when M32_Abort   => result = SPSR_abt()[31:0];
                when M32_Hyp     => result = SPSR_hyp()[31:0];
                when M32_Undef   => result = SPSR_und()[31:0];
                otherwise        => unreachable;
            end;
            return result;
        end;
        setter
            case PSTATE.M of
                when M32_FIQ     => SPSR_fiq()[31:0] = value[31:0];
                when M32_IRQ     => SPSR_irq()[31:0] = value[31:0];
                when M32_Svc     => SPSR_svc()[31:0] = value[31:0];
                when M32_Monitor => SPSR_mon()[31:0] = value[31:0];
                when M32_Abort   => SPSR_abt()[31:0] = value[31:0];
                when M32_Hyp     => SPSR_hyp()[31:0] = value[31:0];
                when M32_Undef   => SPSR_und()[31:0] = value[31:0];
                otherwise        => unreachable;
            end;
        end;
    end;

</div>

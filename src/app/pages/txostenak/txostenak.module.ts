import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

import { IonicModule } from '@ionic/angular';

import { TxostenakPageRoutingModule } from './txostenak-routing.module';

import { TxostenakPage } from './txostenak.page';

@NgModule({
  imports: [
    CommonModule,
    FormsModule,
    IonicModule,
    TxostenakPageRoutingModule
  ],
  declarations: [TxostenakPage]
})
export class TxostenakPageModule {}

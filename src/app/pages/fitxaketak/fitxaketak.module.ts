import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

import { IonicModule } from '@ionic/angular';

import { FitxaketakPageRoutingModule } from './fitxaketak-routing.module';

import { FitxaketakPage } from './fitxaketak.page';

@NgModule({
  imports: [
    CommonModule,
    FormsModule,
    IonicModule,
    FitxaketakPageRoutingModule,
  ],
  declarations: [FitxaketakPage]
})
export class FitxaketakPageModule {}

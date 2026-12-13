import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';

import { FitxaketakPage } from './fitxaketak.page';

const routes: Routes = [
  {
    path: '',
    component: FitxaketakPage
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule],
})
export class FitxaketakPageRoutingModule {}

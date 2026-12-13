import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';

import { TxostenakPage } from './txostenak.page';

const routes: Routes = [
  {
    path: '',
    component: TxostenakPage
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule],
})
export class TxostenakPageRoutingModule {}
